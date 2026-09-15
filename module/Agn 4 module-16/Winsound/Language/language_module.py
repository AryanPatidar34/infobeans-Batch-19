import language_tool_python

tool = language_tool_python.LanguageTool("en-US")

text = "He go to school."

matches = tool.check(text)

print(matches)