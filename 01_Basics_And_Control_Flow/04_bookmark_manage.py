#Bookmark Manage

websites=[]
max = 3
while max > 0 :
    web = input("Enter a website name, without 'hhtps//:'  ").strip().lower()
    max -= 1
    websites.append(f"https//:{web}")
    print(f"('{web}' add, {max} Places left)")
    print(websites)
else:
    print("Bookmark is full, you can't add more")
if len(websites) > 0 :
    websites.sort()
    index=0
    print("Printing Your Bookmark")
    while index < len(websites) :
        print(websites[index])
        index += 1
    else:
        print("Finsh")