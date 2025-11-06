import re
olympiacs = "1928 Amsterdam Games"

match_1928 = re.search("Amsterda",olympiacs)
print(match_1928.group())