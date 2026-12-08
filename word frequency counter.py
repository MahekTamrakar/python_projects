def get_txt(txt):
    txt=txt.lower().split()
    txt_list=txt
    word_count={}
    for i in txt_list:
        if i in word_count:
            word_count[i]=word_count[i]+1
        else:
            word_count[i]=1
    return word_count
txt=input("enter any sentence:")
result=get_txt(txt)

def display_freq(word_count):
    print("COUNTING")
    for i in word_count:
        print(i,"-",word_count[i])
display_freq(result)