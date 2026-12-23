import os, sys, time, random, math, shutil

WORDS = ['SSH','ROOT','TLS','HASH','PACKET','FIREWALL','KERNEL','DNS','TOKEN','CIPHER','PROXY','AES','TCP','ZERO TRUST','SANDBOX','ENTROPY','AUTH']
GLYPHS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&:;'
SPIDER = [r'  \  \       /  /  ',r'   \  \_____/  /   ',r'----\ (o o) /----',r'     / (###) \     ',r'----/ (#####) \----',r'   /  /-----\  \   ',r'  /  /       \  \  ']

def main():
    if os.name == 'nt': os.system('')
    rng = random.Random()
    streams, captures, threads = [], [], []
    size = None; frame = 0; total = 0
    sys.stdout.write('\033[?1049h\033[?25l\033[2J')
    try:
        while True:
            w,h = shutil.get_terminal_size((100,35)); w=min(w-1,180); h=min(h-1,65)
            if w<35 or h<15:
                sys.stdout.write('\033[HEnlarge your terminal (35 x 15 minimum).\033[J');sys.stdout.flush();time.sleep(.3);continue
            if size != (w,h):
                size=(w,h);streams=[rng.uniform(-h,h) for _ in range(w)];threads=[]
            grid=[[(' ',0) for _ in range(w)] for _ in range(h)]
            def put(x,y,s,c):
                if 0<=y<h:
                    for i,ch in enumerate(s):
                        if 0<=x+i<w:grid[y][x+i]=(ch,c)
            def line(x,y,a,b,c):
                n=max(abs(a-x),abs(b-y),1)
                for k in range(n+1):
                    xx=round(x+(a-x)*k/n); yy=round(y+(b-y)*k/n)
                    put(xx,yy,'.' if k%2 else ':',c)
            cx=w//2+int(math.sin(frame*.045)*min(8,w//10));cy=h//2
            for x in range(0,w,2):
                streams[x]+=.35+(x%7)*.13
                if streams[x]>h+12:streams[x]=rng.uniform(-h,0)
                for d in range(12):
                    y=int(streams[x])-d
                    if 2<=y<h-4:put(x,y,rng.choice(GLYPHS),3 if d==0 else 2 if d<4 else 1)
            for ax,ay in [(1,3),(w-2,3),(1,h-5),(w-2,h-5),(w//2,2),(w//2,h-5)]:line(cx,cy,ax,ay,1)
            if frame%14==0:
                word=rng.choice(WORDS);threads.append([rng.randrange(1,max(2,w-len(word))),2,word,0])
            # Each arm has its own motion and can intercept a falling word.
            for item in threads:
                if not item[3]: item[1]+=.45
            for idx in range(8):
                side=-1 if idx<4 else 1
                i=idx%4; phase=frame*.075+idx*1.73
                x0=cx+side*3; y0=cy+round((i-1.5)*.7)
                tx=x0+side*(w*.18+math.sin(phase)*w*.07)
                ty=cy+(i-1.5)*h*.13+math.sin(phase*1.3)*h*.10
                candidates=[o for o in threads if o[3]==idx+1 or (not o[3] and (o[0]-cx)*side>=0 and o[1]>=3 and o[1]<h-4)]
                target=next((o for o in candidates if o[3]==idx+1),None)
                if target is None and candidates:
                    target=min(candidates,key=lambda o:math.hypot((o[0]-tx)/2,o[1]-ty))
                    if math.hypot((target[0]-tx)/2,target[1]-ty)<max(5,h*.35): target[3]=idx+1
                    else: target=None
                if target is not None:
                    target[0]+=(cx-target[0])*.075; target[1]+=(cy-target[1])*.075
                    tx,ty=target[:2]
                px,py=x0,y0
                for k in range(1,25):
                    u=k/24; bend=math.sin(math.pi*u)
                    xx=round(x0+(tx-x0)*u+bend*math.sin(phase+u*5)*w*.055)
                    yy=round(y0+(ty-y0)*u+bend*math.cos(phase+u*4)*h*.13)
                    line(px,py,xx,yy,6 if k<19 else 7);px,py=xx,yy
                put(px,py,'◆',7)
            for item in threads[:]:
                x,y,word,owner=item
                if owner and abs(x-cx)<4 and abs(y-cy)<2:
                    total+=1;captures.append(word);threads.remove(item)
                elif y>=h-4: threads.remove(item)
                else: put(int(x),int(y),'['+word+']',4)
            for j in range(-1,2):
                put(cx-3,cy+j,'███████',5)
            put(0,0,' ARACHNID V3 // CYBER INTELLIGENCE ',4)
            status=f'CAPTURED: {total:05d}';put(w-len(status),1,status,3)
            put(0,h-3,'-'*w,2);put(0,h-2,' INTERCEPTED > '+' | '.join(captures[-6:]),4)
            put(0,h-1,' SIMULATION // OFFLINE     CTRL+C TO EXIT',2)
            palette=['\033[30m','\033[38;2;0;75;24m','\033[38;2;0;170;55m','\033[38;2;65;255;105m','\033[38;2;205;255;190m','\033[38;2;170;55;255m','\033[38;2;155;75;255m','\033[38;2;225;175;255m','\033[38;2;190;120;255m']
            out=['\033[H'];last=-1
            for row in grid:
                for ch,c in row:
                    if c!=last:out.append(palette[c]);last=c
                    out.append(ch)
                out.append('\033[K\n')
            sys.stdout.write(''.join(out));sys.stdout.flush();frame+=1;time.sleep(.045)
    except KeyboardInterrupt:pass
    finally:sys.stdout.write('\033[0m\033[?25h\033[?1049l');sys.stdout.flush()

if __name__=='__main__':main()
