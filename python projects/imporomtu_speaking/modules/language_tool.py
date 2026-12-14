# import language_tool_python
# def grammer_detector(text):

#     tool = language_tool_python.LanguageTool("en-US")

#     checkpoint = tool.check(text)
#     corrected=tool.correct(text)
#     for match in checkpoint:

#         wrong_word = text[
#         match.offset : match.offset + match.error_length
#     ]

#     print("Problem:", wrong_word)
#     print("Message:", match.message)
#     print("Suggestion:", match.replacements)

#     # it correct 

#     corrected_text = tool.correct(text)

#     print("\n-----------------------------")
#     print("Corrected Sentence:")
#     print(corrected_text)

#     return corrected_text
    

import language_tool_python

def grammer_detector(text):

    tool = language_tool_python.LanguageTool("en-US")

    checkpoint = tool.check(text)

    corrected_text = tool.correct(text)

    if not checkpoint:
        print("No grammatical errors found.")

    else:
        for match in checkpoint:

            wrong_word = text[
                match.offset : match.offset + match.error_length
            ]

            print("Problem:", wrong_word)
            print("Message:", match.message)
            print("Suggestion:", match.replacements)
            print("-----------------------------")

    print("\n-----------------------------")
    print("Corrected Sentence:")
    print(corrected_text)

    return corrected_text