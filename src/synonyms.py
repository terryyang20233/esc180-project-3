'''Semantic Similarity: starter code

Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''

import math


def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as
    described in the handout for Project 3.
    '''

    sum_of_squares = 0.0
    for x in vec:
        sum_of_squares += vec[x] * vec[x]

    return math.sqrt(sum_of_squares)

def cosine_similarity(vec1, vec2):
    sum = 0.0
    for key1 in vec1.keys():
        if key1 in vec2.keys():
            sum += vec1[key1] * vec2[key1]
    return sum / (norm(vec1) * norm(vec2))

def build_semantic_descriptors(sentences):
    s_dict = {}
    for sentence in sentences:
        u_sentence = set(sentence)
        for word in u_sentence:
            if word not in s_dict.keys():
                s_dict[word] = {}
            for o_word in u_sentence:
                if o_word != word:
                    s_dict[word][o_word] = s_dict[word].get(o_word, 0) + 1
    return s_dict


def build_semantic_descriptors_from_files(filenames):
    a_text = ""
    w_sentences = [] # ",", "-", "--", ":", ";"
    for filename in filenames:
        with open(filename, 'r', encoding='latin1') as file:
            text = file.read()
            text = text.lower()
            a_text += text
    a_text = a_text.replace("?", ".").replace("!", ".")
    a_text = a_text.replace(",", " ").replace("-", " ").replace("--", " ").replace("-", " ").replace(":", " ").replace(";", " ")

    for sentence in a_text.split("."):
        w_sentences.append(sentence.split())
    return build_semantic_descriptors(w_sentences)

def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    best = choices[0]
    best_v = -1e99
    for choice in choices:
        if choice not in semantic_descriptors.keys() or word not in semantic_descriptors.keys() or not semantic_descriptors[choice] or not semantic_descriptors[word]:
            v = -1
        else:
            v = similarity_fn(semantic_descriptors[choice], semantic_descriptors[word])
        if v > best_v:
            best = choice
            best_v = v
    return best

def run_similarity_test(filename, semantic_descriptors, similarity_fn):
    questions = []
    with open(filename, 'r', encoding='latin1') as file:
        for line in file.readlines():
            question = line.split()
            if len(question) > 2:
                questions.append(question)
    count = 0
    for question in questions:
        choices = question[2:]
        if question[1] == most_similar_word(question[0], choices, semantic_descriptors, similarity_fn):
            count += 1
    return (count * 100) / len(questions)


if __name__ == '__main__':
    print(cosine_similarity({"a": 1, "b": 2, "c": 3},{"b": 4, "c": 5, "d": 6}))

    sentences = [["i", "am", "a", "sick", "man"],
    ["i", "am", "a", "spiteful", "man"],
    ["i", "am", "an", "unattractive", "man"],
    ["i", "believe", "my", "liver", "is", "diseased"],
    ["however", "i", "know", "nothing", "at", "all", "about", "my",
    "disease", "and", "do", "not", "know", "for", "certain",
    "what", "ails", "me"]]
    print(build_semantic_descriptors(sentences))

    sem_descriptors = build_semantic_descriptors_from_files(["wp.txt", "sw.txt"])
    res = run_similarity_test("test.txt", sem_descriptors, cosine_similarity)
    print(res, "of the guesses were correct")