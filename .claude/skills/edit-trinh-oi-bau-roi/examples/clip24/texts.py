import json
W=[w for s in json.load(open('base_words.json')) for w in s]
END=json.load(open('timeline.json')) and 97.46
SUB=[(0,"Trời ơi mấy bà ơi,"),(5,"làm phụ nữ mà\nkhông để chồng chiều á,"),(14,"là mấy ổng rảnh quá, mấy ổng\nđi chiều con khác nha mấy bà!"),
(28,"Hôm nọ tui đăng cái bài gì mà"),(36,"tui lái ô tô\nđi khám thai một mình,"),(45,"xong rồi tui thấy tủi thân á"),
(52,"Xong rồi là mấy bà vô cãi nhau\nquá trời quá đất luôn"),(65,"Xong đa số các bà sẽ bảo là"),(73,"chồng cũng đi làm kiếm tiền mà"),
(80,"Ui, có bà còn nói tui chứ"),(87,"Ui trời ơi, rửng mỡ,\ncó tiền rửng mỡ!"),(96,"Chồng đi làm kiếm tiền\nchứ phải nó đi chơi đâu"),
(107,"Ủa mấy bà, tui đâu có\ntrách gì ảnh đâu,"),(117,"tui chỉ nói là\ntui tủi thân thôi mà"),(126,"Nhưng mà tui nói\ncho mấy bà nghe,"),
(134,"mấy bà phải than nhiều vô,"),(140,"mấy bà phải đòi hỏi nhiều vô,"),(147,"mấy bà phải giành\nquyền lợi nhiều vô"),
(156,"Chứ có nhiều bà á hả,"),(161,"chồng mua hoa tặng, xong bảo:"),(168,"\"Thôi em tiếc tiền anh quá,"),
(174,"anh mua hoa uổng tiền thôi,\nanh để tiền đó anh cất đi"),(187,"rồi anh mua gì anh mua\""),(193,"Rồi xong ổng mua hoa\ntặng con khác!"),
(200,"Tui nói thiệt luôn mấy bà,"),(206,"chưa hết, bây giờ nha,"),(211,"chồng ổng đã không\nmang nặng đẻ đau rồi,"),
(220,"ổng gửi vô có mỗi\ncái con tê tê à mấy bà"),(232,"xong mấy bà mới có bầu,\nmấy bà mang nặng đẻ đau"),(244,"xong mấy bà khổ,\nxong mấy bà đi khám,"),
(253,"mấy bà cũng đợi vậy"),(258,"Thì tại sao không\nđể ổng đợi chung?"),(266,"Có bà nói là chồng vô rồi\ncũng đợi thôi mà"),
(277,"Thì cho ổng ở nhà đó,\nchứ ổng ngồi đó ổng đợi gì"),(290,"Ủa chứ mắc gì mình\nngồi đợi một mình?"),(299,"Tui không hiểu mấy bà luôn á"),
(305,"Nhưng mà mấy ổng không có\nđi cùng bà nhiều,"),(315,"không cảm nhận được sự\nlớn lên mỗi ngày của con á"),(327,"thì có thể đó là đúng hoặc sai"),
(334,"Nhưng mà sau này\nmấy bà đẻ ra là"),(343,"mấy bà vốn có sự kết nối\nnhiều hơn ổng"),(352,"thì mấy bà cũng\nlo cho con hết luôn,"),
(361,"xong tự mấy bà khổ luôn"),(367,"Nhưng mà bản thân tôi\nthì tôi cũng đi làm,"),(377,"cũng kiếm tiền trâu như chồng"),
(383,"Thì tại sao con tôi\nphải lo một mình mấy bà?"),(394,"Đúng không?"),(396,"Nên mấy bà suy nghĩ lại nha")]
T=[]
for k,(i,s) in enumerate(SUB):
    st=W[i][0]-(0.25 if i==299 else 0.05); st=max(0,st)
    if k+1<len(SUB):
        nx=SUB[k+1][0]; en=W[nx][0]-0.05
        if i!=394: en=min(en, W[nx-1][1]+0.6)
    else: en=END
    T.append({"name":f"s{k:02d}","style":"shadow","text":s,"size":58,"cy":1345,"start":round(st,3),"dur":round(en-st,3)})
T+=[{"name":"h1","style":"box_white","text":"Phần 2: Lái ô tô đi khám thai 1 mình","size":52,"cy":300,"start":0,"dur":3.6},
    {"name":"h2","style":"box_pink","text":"…mà bị mấy bà cãi quá trời!","size":52,"cy":395,"start":0,"dur":3.6},
    {"name":"lb","style":"box_pink","text":"Phần 2 · Lái ô tô đi khám thai 1 mình","size":38,"cy":285,"start":3.6,"dur":W[394][0]-3.6},
    {"name":"cta","style":"box_white","text":"Mấy bà thấy sao? Comment nha","size":50,"cy":300,"start":round(W[394][0],3),"dur":round(END-W[394][0],3)}]
json.dump({"texts":T},open('texts.json','w'),ensure_ascii=False,indent=0)
print(len(T))
