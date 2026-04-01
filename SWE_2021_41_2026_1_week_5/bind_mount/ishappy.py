def isHappy(n):
  thislist = [n]
  while(1):
    numstr = str(n)
    length = len(numstr)

    n = 0
    for i in range(length):
      n += int(numstr[i])*int(numstr[i])

    if(n==1): return True
    thislist.append(n)

    for j in range(len(thislist)):
      for k in range(j+1,len(thislist) ):
        if thislist[j]==thislist[k]:
          return False
        
if __name__ == "__main__":
  sample0_output = isHappy(19)
  sample1_output = isHappy(2)

  with open("/app/bind_mount/output.txt", "w") as f:
    f.write(f"19: {sample0_output}\n")
    f.write(f"2: {sample1_output}\n")

    print("Results saved to /app/bind_mount/output.txt")
