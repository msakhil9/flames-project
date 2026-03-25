from fastapi import FastAPI

app = FastAPI()

def flames_fn(boy_name,girl_name):
    boy_name = boy_name.lower()
    girl_name = girl_name.lower()
    boy_name1 = boy_name
    count = 0

    for i in range(len(boy_name1)):
        for j in range(len(girl_name)):
            if i - count < len(boy_name):
                if boy_name1[i] == girl_name[j]:
                    boy_name = boy_name[:i-count] + boy_name[i-count+1:]
                    girl_name = girl_name[:j] + girl_name[j+1:]
                    count += 1
                    break

    left_count = len(boy_name) + len(girl_name)
    flames = list("FLAMES")

    index = 0
    while len(flames) > 1:
        index = (index + left_count - 1) % len(flames)
        flames.pop(index)

    result_dict = {
        'F':"F-FRIENDS\nFriendship means you two vibe best as friends. It’s not a romantic match, but that doesn’t make it any less special. A strong friendship can last longer than many love stories and who knows, many solid relationships start as great friendships anyway.",
        'L': "LOVE\nLove reflects romantic potential. If you get this, chances are there’s emotional chemistry and strong feelings. It’s the kind of result that gets hearts racing, especially if you’ve already had a soft corner for them.",
        'A': "AFFECTION\nAffection lies somewhere between friendship and love. Think of it as a warm connection, someone who genuinely cares for you and vice versa, even if there’s no deep romance involved. It’s comfortable, emotionally safe, and often very healing.",
        'M': "MARRIAGE\nMarriage is a big one. It suggests long-term potential, where you and the other person could truly build a future together. If you’ve been daydreaming about shaadi vibes or planning life together, this result can feel like a green signal from the universe.",
        'E': "ENEMY\nEnemy may sound harsh, but don’t take it too seriously. It just means your energies may clash, or you might constantly misunderstand each other. Opposites can attract too but only if there's awareness and mutual respect.",
        'S': "SISTER\nSister/Brother reflects a pure, non-romantic bond where you see each other more like family. It's about looking out for one another with love and care, minus the romantic complications."
    }

    return result_dict[flames[0]]

@app.get("/flames")
def get_flames(boy:str,girl:str):
    result = flames_fn(boy,girl)
    return {"result": result}