def calculate_love_score(girl_name, boy_name):
    combi_names = (girl_name + boy_name).lower()
    
    t = combi_names.count("t")
    r = combi_names.count("r")
    u = combi_names.count("u")
    e = combi_names.count("e")
    
    ts = t + r + u + e

    l = combi_names.count("l")
    o = combi_names.count("o")
    v = combi_names.count("v")
    e = combi_names.count("e")

    ts2 = l + o + v + e

    ts3 = int(str(ts) + str(ts2))

    print(ts3)



calculate_love_score("xxxxxx", "xxxxxx")