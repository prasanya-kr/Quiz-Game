import json

with open("questions.json") as f:
    qs=json.load(f)
score=0
for q in qs:
    print("\n"+q["question"])
    for i,o in enumerate(q["options"],1):
        print(i,o)
    if int(input("Answer: "))==q["answer"]:
        score+=1
print(f"Score: {score}/{len(qs)}")
