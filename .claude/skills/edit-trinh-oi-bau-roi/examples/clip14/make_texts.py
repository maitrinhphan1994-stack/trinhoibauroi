import json, os
T = os.path.expanduser(os.environ.get("CLIP_DIR", "~/video-tools/tmp/clip14"))
W = json.load(open(f"{T}/voice2_words.json")); END = json.load(open(f"{T}/voice_total.json")) + 0.6
SUB = [("đợt tháng","Đợt tháng 5 mình mới\nchơi trượt tuyết"),("nên mình","nên mình ngã uỳnh uỵch\ncả chục cú 1 ngày"),("mà mình không","mà mình không hề biết\nlà mình có con"),
 ("và kết","Và kết quả là bây giờ\nem bé đã được 20 tuần rồi"),("vậy đó","Vậy đó mà tháng 2,\nkhi mình biết mình có em"),
 ("mình cương","mình cưng như cưng trứng,\nhứng như hứng hoa"),("mà mình vẫn","mà mình vẫn bị sảy thai"),("và mình mong","Mình mong con 1 năm\nmới có lận"),
 ("lúc đó","Lúc đó mình suy sụp lắm"),("đây là","Đây là 3 điều mình đã làm\nđể vượt qua"),("và mình tìm","và tìm lại được\nem bé hiện tại của mình"),
 ("thứ nhất","Cho phép bản thân mình buồn,\nxong rồi buông"),("tầm","Tầm 1 tuần đầu,\nngày nào mình cũng khóc"),("mình không ăn","không ăn, không ngủ\nđược gì hết"),
 ("mình rất","May mắn có chồng và gia đình\n2 bên luôn ở bên cạnh"),("do đó","nên mình cũng vượt qua\nđược nhanh hơn"),
 ("thứ 2","Chăm sóc lại\nsức khỏe của mình"),("bắt đầu","Ăn đầy đủ chất, ngủ sớm"),("mình không nghĩ","Không nghĩ về những việc\nlàm mình stress"),
 ("thứ 3","Tinh thần tuyệt đối thoải mái\nvề việc thả em bé tiếp theo"),("mình hoàn","Mình hoàn toàn\nkhông canh trứng nữa"),
 ("không cần","không cần biết ngày nào\nlà ngày rụng trứng"),("cứ đều","cứ đều đặn sinh hoạt"),("thế là","Thế là em bé lại đến"),
 ("mình nghĩ","Em bé đến là\nem bé sẽ đến thôi"),("các mom","Mom nào cũng đã và đang\ntrong hành trình như mình"),("thì hãy","thì comment xin vía nhé"),
 ("mình nhả","Mình nhả vía cho các mom"),("chúc","Chúc các mom sớm có\nem bé cầu vồng của chính mình")]
norm = lambda x: x.lower().strip(".,!?")
pos = {}; ptr = 0
for k,(a,_) in enumerate(SUB):
    toks = a.split()
    while [norm(W[j][2]) for j in range(ptr, ptr+len(toks))] != toks: ptr += 1
    pos[a] = ptr; ptr += 1
w = lambda a: W[pos[a]][0]
texts = []
for k,(i,s) in enumerate(SUB):
    st = w(i); en = w(SUB[k+1][0]) if k+1 < len(SUB) else END
    texts.append({"name":f"s{k:02d}","style":"shadow","text":s,"size":56 if k==len(SUB)-1 else 60,"cy":1345,"start":round(st,3),"dur":round(en-st,3),"fadein":0.01 if k==0 else 0.05})
LAB = [("h1","box_white","Ngã uỳnh uỵch cả chục cú",70,330,0.0,w("mà mình không"),0.01),
       ("h2","box_pink","…mà không biết đang có bầu",60,450,0.0,w("mà mình không"),0.01),
       ("lc","box_white","Tháng 2: báo tin có em bé",54,1170,w("vậy đó"),w("mà mình vẫn")-w("vậy đó"),0.2),
       ("l0","box_pink","3 điều giúp mình vượt qua",56,1170,w("đây là"),w("thứ nhất")-w("đây là"),0.2),
       ("l1","box_pink","1. Cho phép mình buồn",56,1170,w("thứ nhất"),w("thứ 2")-w("thứ nhất"),0.2),
       ("l2","box_pink","2. Chăm sóc lại sức khỏe",56,1170,w("thứ 2"),w("thứ 3")-w("thứ 2"),0.2),
       ("l3","box_pink","3. Thoải mái, không canh trứng",56,1170,w("thứ 3"),w("thế là")-w("thứ 3"),0.2),
       ("l4","box_pink","Tháng 5, con quay lại rồi",56,1170,w("thế là"),w("các mom")-w("thế là"),0.2),
       ("l5","box_white","Comment \"xin vía\" nha các mom",54,1170,w("các mom"),END-w("các mom"),0.2)]
for n,st,tx,sz,cy,s,d,fi in LAB:
    texts.append({"name":n,"style":st,"text":tx,"size":sz,"cy":cy,"start":round(s,3),"dur":round(d,3),"fadein":fi})
json.dump({"texts":texts}, open(f"{T}/texts2_cfg.json","w"), ensure_ascii=False)
json.dump(texts, open(f"{T}/texts2.json","w"), ensure_ascii=False)
