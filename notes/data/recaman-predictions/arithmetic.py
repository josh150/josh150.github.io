"""Check arithmetic against the recorded Recamán forecasts. No forecast fitting."""
def check():
 x=0
 first={}
 key={0:0}
 repeat=None
 tests={101503:301762,801466:1980343,3007941:3381219,3007132:373682,4078077:10516529,5557238:17059433}
 capture={i for t in tests for i in (t-2,t-1,t)}
 # A byte array suffices for this recorded prefix.
 seen=bytearray(40000000);seen[0]=1
 for i in range(1,max(tests)+1):
  x=x-i if x>i and not seen[x-i] else x+i
  if seen[x] and not repeat:repeat=(i,x)
  seen[x]=1
  if x<=20:first.setdefault(x,i)
  if i<=62 or i in capture or 3007125<=i<=3007134 or i in [100000,777777,3000000,4000000,5555555]:key[i]=x
  if i in (1000000,3000000):assert seen.index(0)==1355
  if i==3000000:assert seen[373688] and seen[373685] and not seen[373682]
 assert repeat==(24,42) and all(key[i]==v for i,v in tests.items())
 assert key[20]==42
 assert first[19]==99734 and first[18]==23 and first[20]==7
 return key
if __name__=='__main__':print(check())
