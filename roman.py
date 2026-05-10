class rn:
    def __init__(self,num):
        self.num=num

    def chracter(self):
        v=[(1000,"M"),
           (900,"CM"),
           (500,"D"),
           (400,"CD"),
           (100,"C"),
           (90,"XC"),
           (50,"L"),
           (40,"XL"),
           (10,"X"),
           (9,'IX'),
           (5,"V"),
           (4,"IV"),
           (1,"I"),]    
        400
        r=""
        for a,b in v:
            while self.num>=a:
                r+=b
                self.num-=a

        return r

n = int(input("Enter number: "))

o = rn(n)

print("Roman Numeral =", o.chracter())            
