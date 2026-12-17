# # * -> Zero or more repetitions - a*
# # + -> one or more repetitions - a+
# # ? -> zero or one repetitions -> a?
# # {n} -> Exactly n repeptitions -> \d{5}
# # {n, }-> At least n repetitions -> \d{3}
# # {n, m} -> between n and m repetitions -> \d{2,5}'

# import re
# print(re.findall(r"ab*", "a ab abb abbb bbb"))

# # import re
# # print(re.findall(r"ab+", "a ab abb abbb bbb"))

# # import re
# # print(re.findall(r"ab?", "a ab abb abbb bbb"))

# text = "123 1234 12345 123456"
# print(re.findall(r"\d{4}", text))

# text = "123 1234 12345 987654 987654321"
# print(re.findall(r"\d{4,6}", text))

# #Anchors
# #It must specify where a pattern must occur

# # ^-Beginning of string
# # $-end of string
# # \b - Word boundary
# # \B- Not a word boundary


# import re
# text = "Python is easy"
# print(bool(re.search(r"^Python", text)))