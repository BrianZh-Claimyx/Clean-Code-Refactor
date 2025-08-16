def c(x, y):
    return x * y

def main():
    i = [{"n": "apple", "p": 1.2, "q": 10},
         {"n": "banana", "p": 0.8, "q": 5}]
    
    t = 0
    for it in i:
        t += c(it["p"], it["q"])
        print(it["n"], "cost:", it["p"] * it["q"])
    
    print("TOTAL:", t, "with tax:", t + (t * 0.07))

if __name__ == "__main__":
    main()