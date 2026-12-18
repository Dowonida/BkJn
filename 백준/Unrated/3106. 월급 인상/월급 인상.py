import sys
input = sys.stdin.readline
'''
알고리즘 전략
트리의 각 노드에 시작인덱스, 완료인덱스를 저장
조회는 그냥 자기 구간 조회하면 됨
조회한 다음에 업데이트하면 업데이트 숫자 문제없이 세기 가능
업데이트는 그냥 자기 시작노드에 값만 넣어주면 됨
처음에는 0이지만 신입이 들어오면 값 채우면 됨
'''
N = int(input())+1

P = [0]
V = [int(input())]
S = [[] for _ in range(N)]
D = [0]*N
for i in range(1,N):
    a,b = map(int,input().split())
    P.append(b)
    V.append(a)
    S[b].append(i)

idxs = [[-1,-1] for _ in range(N)]
stk = [0]
cnt = 1
idxs[0] = [0,0]
while stk:
    cur = stk[-1]
    if not S[cur]:
        p = P[cur]
        idxs[p][1] = max(idxs[p][1], idxs[cur][1])
        stk.pop()
        continue
    s = S[cur].pop()
    D[s] = D[cur]+1
    idxs[s] = [cnt,cnt]
    cnt += 1
    stk.append(s)

PP = [P]
for i in range(max(D).bit_length()-1):
    p = PP[-1]
    pp = [p[p[i]] for i in  range(N)]
    PP.append(pp)

seg = [0]*2*(N+1)
seg[N] = V[0]
for i in  range(N-1,0,-1):
    seg[i] = max(seg[i*2],seg[i*2+1])

for i in range(1,N):
    v = V[i]
    top_d = i
    for P in PP[::-1]: # 높은 뎁스부터 탐색
        n = P[top_d]
        s,e = idxs[n]
        s+=N
        e+=N+1
        max_v = 0
        while s<e:
            if s%2:
                max_v = max(max_v, seg[s])
                s += 1
            if e%2:
                e -= 1
                max_v = max(max_v, seg[e])
            s//=2
            e//=2
        if max_v<v:
            top_d = n
    print(D[i]-D[top_d])
    idx = idxs[i][0]+N
    while idx:
        seg[idx] = max(seg[idx],v)
        idx//=2

