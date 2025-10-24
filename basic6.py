def how_many_ant(hp):
    ant_power = [5, 3, 1]
    count = 0
    for power in ant_power:
        count += hp // power
        hp %= power
    return count

def how_many_ant2(hp):
    return hp // 5 + (hp % 5) // 3 + (hp % 5 % 3)

# print(how_many_ant(23))
# print(how_many_ant(24))
# print(how_many_ant2(999))

morse = { 
    '.-':'a','-...':'b','-.-.':'c','-..':'d','.':'e','..-.':'f',
    '--.':'g','....':'h','..':'i','.---':'j','-.-':'k','.-..':'l',
    '--':'m','-.':'n','---':'o','.--.':'p','--.-':'q','.-.':'r',
    '...':'s','-':'t','..-':'u','...-':'v','.--':'w','-..-':'x',
    '-.--':'y','--..':'z'
}

def decryption(letter):
    result = ''
    for code in letter.split(' '):
        if code in morse:
            result += morse[code]
        else:
            result += ' '
    return result

def decryption2(letter):
    return ''.join(morse.get(code, ' ') for code in letter.split(' '))

# print(decryption(".... . .-.. .-.. ---"))
# print(decryption2(".--. -.-- - .... --- -."))

def win_at_rsp(rsp):
    win_rsp = {"2":"0", "0":"5", "5":"2"}
    result = ""
    for win in rsp:
        if win in win_rsp:
            result += win_rsp[win]
        else:
            result += " "
    return result

def win_at_rsp2(rsp):
    win_rsp = {"2":"0", "0":"5", "5":"2"}
    return ''.join(win_rsp.get(ch, ' ') for ch in rsp)

# print(win_at_rsp("2"))
# print(win_at_rsp2("205"))

from itertools import combinations
def num_of_cases(balls, share):
    ball_arr = list(range(1, balls+1))
    return len(list(combinations(ball_arr, share)))

def num_of_cases2(balls, share):
    result = 0
    
    def dfs(start, count):
        nonlocal result
        if count == share:
            result += 1
            return
        for i in range(start, balls):
            dfs(i + 1, count + 1)
    
    dfs(0, 0)
    return result

import math
def num_of_cases3(balls, share):
    return math.comb(balls, share)

print(num_of_cases(3, 2))
print(num_of_cases2(5, 3))