from flask import Flask, render_template_string, request, redirect, url_for, session
import hashlib

app = Flask(__name__)
app.secret_key = 'gta5_shop_2026'

# ========== 5 TÀI KHOẢN CỦA BẠN ==========
san_pham = [
    {
        'id': 1,
        'ten': 'SV1 - LV4X | Có Flash | Còn 150k$ | Có Issi2',
        'gia': 350000,
        'mo_ta': '✅ Flash sẵn\n✅ Tiền trong game: 150.000$\n✅ Xe Issi2\n✅ Tên tiếng Anh\n✅ An toàn, không bảo mật email',
        'anh_chinh': 'https://files.catbox.moe/7qs9ic.jpg',
        'anhs': [
            'https://files.catbox.moe/7qs9ic.jpg',
            'https://files.catbox.moe/ky9dht.jpg',
            'https://files.catbox.moe/yckjmi.jpg',
            'https://files.catbox.moe/tjyxgg.jpg'
        ]
    },
    {
        'id': 2,
        'ten': 'SV1 - LV3X | Có Koe | Như Hình',
        'gia': 280000,
        'mo_ta': '✅ Có xe Koe\n✅ Cấp 3x\n✅ Hình ảnh thực tế\n✅ An toàn sử dụng',
        'anh_chinh': 'https://files.catbox.moe/r8mzcl.jpg',
        'anhs': [
            'https://files.catbox.moe/r8mzcl.jpg',
            'https://files.catbox.moe/v6a06s.jpg',
            'https://files.catbox.moe/2czchr.jpg',
            'https://files.catbox.moe/dktnyo.jpg',
            'https://files.catbox.moe/lv33gf.jpg'
        ]
    },
    {
        'id': 3,
        'ten': 'SV1 - LV4X | Có Poscher | Còn 350k$ | Tên Anh',
        'gia': 450000,
        'mo_ta': '✅ Xe Poscher\n✅ Tiền trong game: 350.000$\n✅ Tên tiếng Anh\n✅ Đồ đạc đầy đủ\n✅ An toàn lâu dài',
        'anh_chinh': 'https://files.catbox.moe/1ngsh8.jpg',
        'anhs': [
            'https://files.catbox.moe/1ngsh8.jpg',
            'https://files.catbox.moe/la19jx.jpg',
            'https://files.catbox.moe/s9qdma.jpg',
            'https://files.catbox.moe/jb5fsb.jpg',
            'https://files.catbox.moe/tm52le.jpg',
            'https://files.catbox.moe/nf4zno.jpg'
        ]
    },
    {
        'id': 4,
        'ten': 'SV1 - LV4X | Xăm Mặt | Đồ Đầy Đủ | Balo Bombox',
        'gia': 500000,
        'mo_ta': '✅ Xăm mặt như hình\n✅ Đồ đạc đầy đủ\n✅ Có Koe + Balo Bombox\n✅ Tên tiếng Anh\n✅ Hình ảnh thực tế',
        'anh_chinh': 'https://files.catbox.moe/h8cyyi.jpg',
        'anhs': [
            'https://files.catbox.moe/h8cyyi.jpg',
            'https://files.catbox.moe/57hy3a.jpg',
            'https://files.catbox.moe/3u1fxs.jpg',
            'https://files.catbox.moe/pzly1a.jpg'
        ]
    },
    {
        'id': 5,
        'ten': 'SV1 - LV5X | Có Vespa + Civic | Còn 50k$',
        'gia': 650000,
        'mo_ta': '✅ Xe Vespa\n✅ Xe Civic\n✅ Tiền trong game: 50.000$\n✅ Cấp 5x cao\n✅ Hình ảnh thực tế',
        'anh_chinh': 'https://files.catbox.moe/dbbm3y.jpg',
        'anhs': [
            'https://files.catbox.moe/dbbm3y.jpg',
            'https://files.catbox.moe/roila0.jpg',
            'https://files.catbox.moe/tvm750.jpg',
            'https://files.catbox.moe/k3nxke.jpg',
            'https://files.catbox.moe/c2vdvn.jpg',
            'https://files.catbox.moe/s0emog.jpg'
        ]
    }
]

# ========== HỆ THỐNG ĐĂNG NHẬP ==========
users = {}

def ma_pass(mk):
    return hashlib.md5(mk.encode()).hexdigest()

dang_ky_html = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Đăng Ký - GTA5 VN SHOP</title>
    <style>
        body{background: #1e293b; font-family: Arial; color: white; display: flex; justify-content: center; padding-top: 80px; margin:0;}
        .box{background: rgba(255,255,255,0.05); padding: 30px; border-radius: 12px; width: 320px; border: 1px solid rgba(255,255,255,0.1);}
        h2{text-align:center; margin-top:0; color: #f59e0b;}
        input{width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0 14px; border: none; border-radius: 6px; font-size: 15px;}
        button{background: #f59e0b; border: none; padding: 11px; width: 100%; border-radius: 6px; font-weight: bold; font-size: 16px; cursor: pointer; color: #111;}
        .bao{padding:10px; margin-bottom:15px; border-radius:6px; text-align:center;}
        .thanhcong{background:#16a34a;}
        .loi{background:#dc2626;}
        a{color:#f59e0b; text-decoration:none;}
        p{text-align:center; margin-top:18px; font-size:14px;}
    </style>
</head>
<body>
<div class="box">
    <h2>Đăng Ký</h2>
    {% if tb %}<div class="bao {{kt}}">{{tb}}</div>{% endif %}
    <form method="POST">
        <label>Tên đăng nhập</label>
        <input type="text" name="user" required>
        <label>Mật khẩu (tối thiểu 6 ký tự)</label>
        <input type="password" name="pass" required>
        <button>Đăng Ký</button>
    </form>
    <p>Đã có tài khoản? <a href="/dang-nhap">Đăng nhập</a></p>
    <p><a href="/">← Quay lại trang chủ</a></p>
</div>
</body>
</html>
'''

dang_nhap_html = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Đăng Nhập - GTA5 VN SHOP</title>
    <style>
        body{background: #1e293b; font-family: Arial; color: white; display: flex; justify-content: center; padding-top: 80px; margin:0;}
        .box{background: rgba(255,255,255,0.05); padding: 30px; border-radius: 12px; width: 320px; border: 1px solid rgba(255,255,255,0.1);}
        h2{text-align:center; margin-top:0; color: #f59e0b;}
        input{width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0 14px; border: none; border-radius: 6px; font-size: 15px;}
        button{background: #f59e0b; border: none; padding: 11px; width: 100%; border-radius: 6px; font-weight: bold; font-size: 16px; cursor: pointer; color: #111;}
        .bao{padding:10px; margin-bottom:15px; border-radius:6px; text-align:center;}
        .thanhcong{background:#16a34a;}
        .loi{background:#dc2626;}
        a{color:#f59e0b; text-decoration:none;}
        p{text-align:center; margin-top:18px; font-size:14px;}
    </style>
</head>
<body>
<div class="box">
    <h2>Đăng Nhập</h2>
    {% if tb %}<div class="bao {{kt}}">{{tb}}</div>{% endif %}
    <form method="POST">
        <label>Tên đăng nhập</label>
        <input type="text" name="user" required>
        <label>Mật khẩu</label>
        <input type="password" name="pass" required>
        <button>Đăng Nhập</button>
    </form>
    <p>Chưa có tài khoản? <a href="/dang-ky">Đăng ký</a></p>
    <p><a href="/">← Quay lại trang chủ</a></p>
</div>
</body>
</html>
'''

# ========== TRANG CHỦ - GIỮ NGUYÊN GIAO DIỆN NHƯ BẠN MUỐN ==========
home_html = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>GTA5 VN SHOP</title>
    <style>
        *{margin:0; padding:0; box-sizing:border-box;}
        body{font-family: Arial, sans-serif; background: #111; color: #fff;}
        header{background: #222; padding: 15px 20px; display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #f97316;}
        h1{font-size: 22px; color: #f97316;}
        .menu a{color: #fff; text-decoration: none; margin-left: 15px; font-size: 14px;}
        .menu a:hover{color: #f97316;}
        .container{max-width: 1200px; margin: 0 auto; padding: 20px;}
        h2{text-align: center; color: #f97316; margin: 20px 0; font-size: 24px;}
        .grid{display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px;}
        .card{background: #222; border-radius: 8px; overflow: hidden; border: 1px solid #333; transition: 0.2s;}
        .card:hover{border-color: #f97316; transform: translateY(-3px);}
        .card img{width: 100%; height: 160px; object-fit: cover;}
        .card-body{padding: 15px;}
        .card h3{font-size: 14px; margin-bottom: 10px; line-height: 1.4;}
        .price{font-size: 18px; color: #f97316; font-weight: bold; margin-bottom: 12px;}
        .btn{display: block; background: #f97316; color: #000; text-align: center; padding: 8px; border-radius: 4px; text-decoration: none; font-size: 14px; font-weight: bold;}
        .btn:hover{background: #ea580c;}
        .user-info{font-size: 13px; color: #aaa;}
    </style>
</head>
<body>
    <header>
        <h1>🎮 GTA5 VN SHOP</h1>
        <div class="menu">
            {% if ten_dang_nhap %}
                <span class="user-info">👋 {{ten_dang_nhap}}</span>
                <a href="/dang-xuat">Đăng Xuất</a>
            {% else %}
                <a href="/dang-ky">Đăng Ký</a>
                <a href="/dang-nhap">Đăng Nhập</a>
            {% endif %}
        </div>
    </header>
    <div class="container">
        <h2>🔥 ACC CÓ TÀI SẢN 🔥</h2>
        <div class="grid">
            {% for acc in san_pham %}
            <div class="card">
                <img src="{{acc.anh_chinh}}" alt="{{acc.ten}}">
                <div class="card-body">
                    <h3>{{acc.ten}}</h3>
                    <div class="price">{{ "{:,.0f}".format(acc.gia) }}đ</div>
                    <a href="/chi-tiet/{{acc.id}}" class="btn">Xem Chi Tiết</a>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
'''

# ========== TRANG CHI TIẾT ==========
chi_tiet_html = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{acc.ten}} - GTA5 VN SHOP</title>
    <style>
        *{margin:0; padding:0; box-sizing:border-box;}
        body{font-family: Arial, sans-serif; background: #111; color: #fff;}
        .back{padding: 12px 20px; background: #222; border-bottom: 1px solid #333;}
        .back a{color: #f97316; text-decoration: none; font-size: 14px;}
        .container{max-width: 900px; margin: 0 auto; padding: 20px;}
        h2{color: #f97316; margin-bottom: 10px;}
        .price{font-size: 26px; color: #f97316; font-weight: bold; margin-bottom: 20px;}
        .desc{background: #222; padding: 20px; border-radius: 6px; margin-bottom: 25px; line-height: 1.8; white-space: pre-line; border: 1px solid #333;}
        h3{margin: 25px 0 15px; font-size: 16px; border-bottom: 1px solid #333; padding-bottom: 8px; color: #f97316;}
        .imgs{display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 10px;}
        .imgs img{width: 100%; height: 130px; object-fit: cover; border-radius: 4px; border: 1px solid #333;}
    </style>
</head>
<body>
    <div class="back"><a href="/">← Quay lại</a></div>
    <div class="container">
        <h2>{{acc.ten}}</h2>
        <div class="price">{{ "{:,.0f}".format(acc.gia) }}đ</div>
        <div class="desc">{{acc.mo_ta}}</div>
        <h3>📸 Hình ảnh chi tiết</h3>
        <div class="imgs">
            {% for anh in acc.anhs %}
            <img src="{{anh}}" alt="Hình ảnh">
            {% endfor %}
        </div>
    </div>
</body>
</html>
'''

# ========== ROUTE ==========
@app.route('/dang-ky', methods=['GET','POST'])
def dang_ky():
    tb, kt = '', ''
    if request.method == 'POST':
        u = request.form.get('user','').strip()
        p = request.form.get('pass','')
        if not u or not p:
            tb, kt = 'Vui lòng điền đầy đủ thông tin!', 'loi'
        elif u in users:
            tb, kt = 'Tên đăng nhập đã tồn tại!', 'loi'
        elif len(p) < 6:
            tb, kt = 'Mật khẩu phải có ít nhất 6 ký tự!', 'loi'
        else:
            users[u] = ma_pass(p)
            return redirect(url_for('dang_nhap', t='ok'))
    return render_template_string(dang_ky_html, tb=tb, kt=kt)

@app.route('/dang-nhap', methods=['GET','POST'])
def dang_nhap():
    tb, kt = '', ''
    if request.args.get('t') == 'ok':
        tb = 'Đăng ký thành công! Vui lòng đăng nhập.'
        kt = 'thanhcong'
    if request.method == 'POST':
        u = request.form.get('user','').strip()
        p = request.form.get('pass','')
        if u in users and users[u] == ma_pass(p):
            session['user'] = u
            return redirect(url_for('trang_chu'))
        else:
            tb = 'Tên đăng nhập hoặc mật khẩu sai!'
            kt = 'loi'
    return render_template_string(dang_nhap_html, tb=tb, kt=kt)

@app.route('/dang-xuat')
def dang_xuat():
    session.pop('user', None)
    return redirect(url_for('trang_chu'))

@app.route('/')
def trang_chu():
    ten = session.get('user')
    return render_template_string(home_html, san_pham=san_pham, ten_dang_nhap=ten)

@app.route('/chi-tiet/<int:sp_id>')
def chi_tiet(sp_id):
    acc = None
    for sp in san_pham:
        if sp['id'] == sp_id:
            acc = sp
            break
    if not acc:
        return 'Không tìm thấy tài khoản!'
    return render_template_string(chi_tiet_html, acc=acc)

if __name__ == '__main__':
    app.run(debug=True)
