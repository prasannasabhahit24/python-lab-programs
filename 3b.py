f=open('sample.txt','w')
f.write('fvgbibjkgin khilvurthiuerhtjnbkniohoklk/tghno-/n bfgbkelgieh')
f.close()

f=open('sample.txt','r')
content=f.read()
f.close()


lines=content.split('/n')
words=content.split()
characters=content

print('no of lines',len(lines))

print('no of words',len(words))
print('no of characters',len(characters))


#count word with maximum frequency
count={}
for word in words:
    count[word]=count.get(word,0)+1

most_freq=max(count,key=count.get)
print('word with max frequency:',most_freq)    
