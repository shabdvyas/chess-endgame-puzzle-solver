# Chess Endgame Puzzle Solver (King + Queen vs King)
def sq_name(r,c):return "abcdefgh"[c]+str(8-r)
def inside(r,c):return 0<=r<8 and 0<=c<8
def queen_attacks(qr,qc,blockers):
    attacks=set()
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
        r,c=qr+dr,qc+dc
        while inside(r,c):
            attacks.add((r,c))
            if (r,c) in blockers:break
            r+=dr;c+=dc
    return attacks
def king_attacks(kr,kc):
    return {(kr+dr,kc+dc) for dr in(-1,0,1) for dc in(-1,0,1) if (dr or dc) and inside(kr+dr,kc+dc)}
def analyse(white_king,queen,black_king):
    results=[]
    for qr in range(8):
        for qc in range(8):
            if (qr,qc) in (white_king,black_king):continue
            if (qr,qc) not in queen_attacks(queen[0],queen[1],{white_king,black_king}):continue
            attacks=queen_attacks(qr,qc,{white_king})|king_attacks(*white_king)
            in_check=black_king in queen_attacks(qr,qc,{white_king})
            escapes=[(black_king[0]+dr,black_king[1]+dc) for dr in(-1,0,1) for dc in(-1,0,1)
                     if (dr or dc) and inside(black_king[0]+dr,black_king[1]+dc)
                     and (black_king[0]+dr,black_king[1]+dc) not in attacks
                     and (black_king[0]+dr,black_king[1]+dc)!=(qr,qc)]
            # queen can be captured if adjacent and undefended
            can_capture=(qr,qc) in king_attacks(*black_king) and (qr,qc) not in king_attacks(*white_king)
            if can_capture:escapes.append((qr,qc))
            mate=in_check and not escapes
            results.append({"move":"Q"+sq_name(qr,qc),"check":in_check,"mate":mate,"escapes":len(escapes)})
    return sorted(results,key=lambda x:(not x["mate"],not x["check"],x["escapes"]))
if __name__=="__main__":
    # White: Kc6, Qb1 ; Black: Ka8  -> Qb7 is mate
    wk=(2,2);q=(7,1);bk=(0,0)
    print("Puzzle: White Kc6 Qb1, Black Ka8. Find mate in 1.")
    for r in analyse(wk,q,bk)[:5]:
        print(r["move"],"check" if r["check"] else "","CHECKMATE" if r["mate"] else f"escapes={r['escapes']}")
