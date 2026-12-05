from flask import Flask, render_template_string, request, session, redirect, url_for, flash
import hashlib

app = Flask(__name__)
app.secret_key = 'gta5vn_shop_2026_secure'

# Lưu tài khoản đơn giản trong bộ nhớ
users = {}

san_pham = [
    # === ACC 1 ===
    {
        'id': 1,
        'nhom': 'ACC CÓ TÀI SẢN',
        'ten': 'GTA 5 VN - Tài khoản đầy đủ',
        'gia': '350.000 VNĐ',
        'mo_ta': '✅ Bản quyền GTA 5 Online\n✅ Tất cả DLC mở khóa\n✅ Tiền trong game: 150.000$\n✅ Cấp bậc: 120+\n✅ An toàn không bao đăng',
        'hinh_anh': 'https://files.catbox.moe/x0asro.jpg',
        'hinh_anh2': 'https://files.catbox.moe/ky9dht.jpg',
        'hinh_anh3': 'https://files.catbox.moe/yckjmi.jpg',
        'hinh_anh4': 'https://files.catbox.moe/tjyxgg.jpg',
        'hinh_anh5': 'https://files.catbox.moe/7qs9ic.jpg',
        'trang_thai': 'Còn hàng'
    },
    # === ACC 2 ===
    {
        'id': 2,
        'nhom': 'ACC CÓ TÀI SẢN',
        'ten': 'GTA 5 VN - SV1 LV3X',
        'gia': '150.000 VNĐ',
        'mo_ta': '✅ Cấp bậc: SV1 - LV3X\n✅ Có Koe\n✅ Đồ như hình',
        'hinh_anh': 'https://files.catbox.moe/r8mzcl.jpg',
        'hinh_anh2': 'https://files.catbox.moe/v6a06s.jpg',
        'hinh_anh3': 'https://files.catbox.moe/2czchr.jpg',
        'hinh_anh4': 'https://files.catbox.moe/dktnyo.jpg',
        'hinh_anh5': 'https://files.catbox.moe/lv33gf.jpg',
        'trang_thai': 'Còn hàng'
    },
    # === ACC 3 ===
    {
        'id': 3,
        'nhom': 'ACC CÓ TÀI SẢN',
        'ten': 'GTA 5 VN - SV1 LV4X',
        'gia': '350.000 VNĐ',
        'mo_ta': '✅ Cấp bậc: SV1 - LV4X\n✅ Có Poscher\n✅ Còn 350.000$ trong game\n✅ Tên tiếng Anh\n✅ Đồ như hình',
        'hinh_anh': 'https://files.catbox.moe/1ngsh8.jpg',
        'hinh_anh2': 'https://files.catbox.moe/la19jx.jpg',
        'hinh_anh3': 'https://files.catbox.moe/s9qdma.jpg',
        'hinh_anh4': 'https://files.catbox.moe/jb5fsb.jpg',
        'hinh_anh5': 'https://files.catbox.moe/tm52le.jpg',
        'hinh_anh6': 'https://files.catbox.moe/nf4zno.jpg',
        'trang_thai': 'Còn hàng'
    },
    # === ACC 4 ===
    {
        'id': 4,
        'nhom': 'ACC CÓ TÀI SẢN',
        'ten': 'GTA 5 VN - SV1 LV4X',
        'gia': '400.000 VNĐ',
        'mo_ta': '✅ Cấp bậc: SV1 - LV4X\n✅ Có xăm mặt\n✅ Có đồ như hình\n✅ Có Koe\n✅ Có ba lô Bombox\n✅ Tên tiếng Anh',
        'hinh_anh': 'https://files.catbox.moe/h8cyyi.jpg',
        'hinh_anh2': 'https://files.catbox.moe/57hy3a.jpg',
        'hinh_anh3': 'https://files.catbox.moe/3u1fxs.jpg',
        'hinh_anh4': 'https://files.catbox.moe/pzly1a.jpg',
        'trang_thai': 'Còn hàng'
    },
    # === ACC 5 ===
    {
        'id': 5,
        'nhom': 'ACC CÓ TÀI SẢN',
        'ten': 'GTA 5 VN - SV1 LV5X',
        'gia': 'Điền giá tiền VNĐ',
        'mo_ta': '✅ Cấp bậc: SV1 - LV5X\n✅ Có xe Vespa\n✅ Có xe Civic\n✅ Còn 50.000$ trong game\n✅ Đồ như hình',
        'hinh_anh': 'https://files.catbox.moe/dbbm3y.jpg',
        'hinh_anh2': 'https://files.catbox.moe/roila0.jpg',
        'hinh_anh3': 'https://files.catbox.moe/tvm750.jpg',
        'hinh_anh4': 'https://files.catbox.moe/k3nxke.jpg',
        'hinh_anh5': 'https://files.catbox.moe/c2vdvn.jpg',
        'hinh_anh6': 'https://files.catbox.moe/s0emog.jpg',
        'trang_thai': 'Còn hàng'
    }
]

def ma_hoa_mat_khau(matkhau):
    return hashlib.md5(matkhau.encode()).hexdigest()

@app.route('/dang-ky', methods=['GET', 'POST'])
def dang_ky():
    if request.method == 'POST':
        ten_dang_nhap = request.form.get('tendangnhap', '').strip()
        mat_khau = request.form.get('matkhau', '')
        xac_nhan_mk = request.form.get('xacnhan_mk', '')
        
        if not ten_dang_nhap or not mat_khau:
            thong_bao = 'Vui lòng điền đầy đủ thông tin!'
            kieu = 'warning'
        elif ten_dang_nhap in users:
            thong_bao = 'Tên đăng nhập đã tồn tại!'
            kieu = 'danger'
        elif mat_khau != xac_nhan_mk:
            thong_bao = 'Mật khẩu xác nhận không khớp!'
            kieu = 'danger'
        elif len(mat_khau) < 6:
            thong_bao = 'Mật khẩu ít nhất 6 ký tự!'
            kieu = 'warning'
        else:
            users[ten_dang_nhap] = ma_hoa_mat_khau(mat_khau)
            thong_bao = 'Đăng ký thành công! Vui lòng đăng nhập.'
            kieu = 'success'
            return render_template_string(dang_ky_html, tb=thong_bao, kieu=kieu)
    
    return render_template_string(dang_ky_html)

@app.route('/dang-nhap', methods=['GET', 'POST'])
def dang_nhap():
    if request.method == 'POST':
        ten_dang_nhap = request.form.get('tendangnhap', '').strip()
        mat_khau = request.form.get('matkhau', '')
        
        if ten_dang_nhap in users and users[ten_dang_nhap] == ma_hoa_mat_khau(mat_khau):
            session['nguoi_dung'] = ten_dang_nhap
            return redirect(url_for('home'))
        else:
            thong_bao = 'Tên đăng nhập hoặc mật khẩu sai!'
            kieu = 'danger'
            return render_template_string(dang_nhap_html, tb=thong_bao, kieu=kieu)
    
    return render_template_string(dang_nhap_html)

@app.route('/dang-xuat')
def dang_xuat():
    session.pop('nguoi_dung', None)
    return redirect(url_for('home'))

@app.route('/')
def home():
    ten_nguoi_dung = session.get('nguoi_dung')
    return render_template_string(home_html, san_pham=san_pham, ten_nguoi_dung=ten_nguoi_dung)

@app.route('/chi-tiet/<int:sp_id>')
def chi_tiet(sp_id):
    for sp in san_pham:
        if sp['id'] == sp_id:
            acc = sp
            break
    return render_template_string(chi_tiet_html, acc=acc)

# ========== GIAO DIỆN ==========

dang_ky_html = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>Đăng Ký - GTA5 VN SHOP</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); min-height: 100vh; color: white;}
        .card {background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px;}
        .btn-warning {font-weight: bold;}
    </style>
</head>
<body class="d-flex align-items-center justify-content-center">
    <div class="card p-4" style="width: 100%; max-width: 420px;">
        <h2 class="text-center mb-4">📝 Đăng Ký Tài Khoản</h2>
        
        {% if tb %}
        <div class="alert alert-{{ kieu }} py-2">{{ tb }}</div>
        {% endif %}
        
        <form method="POST">
            <div class="mb-3">
                <label class="form-label">Tên đăng nhập</label>
                <input type="text" name="tendangnhap" class="form-control" required>
            </div>
            <div class="mb-3">
                <label class="form-label">Mật khẩu</label>
                <input type="password" name="matkhau" class="form-control" required>
            </div>
            <div class="mb-4">
                <label class="form-label">Xác nhận mật khẩu</label>
                <input type="password" name="xacnhan_mk" class="form-control" required>
            </div>
            <button type="submit" class="btn btn-warning w-100 text-dark fw-bold">Đăng Ký</button>
        </form>
        <p class="text-center mt-3">
            Đã có tài khoản? <a href="/dang-nhap" class="text-warning">Đăng nhập</a>
        </p>
        <p class="text-center mb-0">
            <a href="/" class="text-white-50">← Quay lại Shop</a>
        </p>
    </div>
</body>
</html>
'''

dang_nhap_html = '''
<!DOCTYPE html>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>🏪 GTA5 VN - Shop Bán Tài Khoản</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); min-height: 100vh; color: white;}
        .navbar {background: rgba(0,0,0,0.3) !important; border-bottom: 2px solid #f59e0b;}
        .card {background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; transition: transform 0.3s;}
        .card:hover {transform: translateY(-5px); border-color: #f59e0b;}
        .gia {color: #f59e0b; font-weight: bold; font-size: 22px;}
        .badge-con-hang {background: #10b981;}
        .anh-sp {height: 180px; object-fit: cover; border-radius: 8px;}
        .nhom-tieu-de {border-bottom: 2px solid #f59e0b; padding-bottom: 10px; margin: 40px 0 20px;}
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark mb-5">
        <div class="container">
            <a class="navbar-brand fw-bold fs-4" href="/">🏪 GTA5 VN SHOP</a>
            <span class="text-warning d-none d-md-inline">Chuyên tài khoản GTA 5 Việt Nam</span>
            <div class="ms-auto">
                <a href="/nap-tien" class="btn btn-outline-warning btn-sm me-2">💰 Nạp Tiền</a>
                {% if ten_nguoi_dung %}
                    <span class="text-white me-2">👋 Xin chào, {{ ten_nguoi_dung }}</span>
                    <a href="/dang-xuat" class="btn btn-outline-light btn-sm">Đăng xuất</a>
                {% else %}
                    <a href="/dang-nhap" class="btn btn-outline-light btn-sm me-2">Đăng nhập</a>
                    <a href="/dang-ky" class="btn btn-warning btn-sm text-dark fw-bold">Đăng ký</a>
                {% endif %}
            </div>
        </div>
    </nav>

    <div class="container">
        <h2 class="text-center mb-5">🔥 SẢN PHẨM CỦA CHÚNG TÔI</h2>
        
        <h3 class="nhom-tieu-de text-warning">📂 ACC CÓ TÀI SẢN</h3>
        <div class="row g-4">
            {% for sp in san_pham %}
            <div class="col-md-4 col-sm-6">
                <div class="card p-3 h-100">
                    {% if sp.hinh_anh %}
                    <img src="{{ sp.hinh_anh }}" class="anh-sp w-100 mb-3" alt="{{ sp.ten }}">
                    {% else %}
                    <div class="bg-secondary rounded mb-3 d-flex align-items-center justify-content-center" style="height: 180px;">
                        <span class="text-white-50">Hình ảnh GTA 5</span>
                    </div>
                    {% endif %}
                    
                    <h5 class="card-title">{{ sp.ten }}</h5>
                    <span class="badge badge-con-hang mb-2">{{ sp.trang_thai }}</span>
                    <p class="gia mb-3">{{ sp.gia }}</p>
                    <a href="/chi-tiet/{{ sp.id }}" class="btn btn-warning w-100 text-dark fw-bold">Xem Chi Tiết</a>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
'''

home_html = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>🏪 GTA5 VN - Shop Bán Tài Khoản</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); min-height: 100vh; color: white;}
        .navbar {background: rgba(0,0,0,0.3) !important; border-bottom: 2px solid #f59e0b;}
        .card {background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; transition: transform 0.3s;}
        .card:hover {transform: translateY(-5px); border-color: #f59e0b;}
        .gia {color: #f59e0b; font-weight: bold; font-size: 22px;}
        .badge-con-hang {background: #10b981;}
        .anh-sp {height: 180px; object-fit: cover; border-radius: 8px;}
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark mb-5">
        <div class="container">
            <a class="navbar-brand fw-bold fs-4" href="/">🏪 GTA5 VN SHOP</a>
            <span class="text-warning d-none d-md-inline">Chuyên tài khoản GTA 5 Việt Nam</span>
            <div class="ms-auto">
                {% if ten_nguoi_dung %}
                    <span class="text-white me-2">👋 Xin chào, {{ ten_nguoi_dung }}</span>
                    <a href="/dang-xuat" class="btn btn-outline-light btn-sm">Đăng xuất</a>
                {% else %}
                    <a href="/dang-nhap" class="btn btn-outline-light btn-sm me-2">Đăng nhập</a>
                    <a href="/dang-ky" class="btn btn-warning btn-sm text-dark fw-bold">Đăng ký</a>
                {% endif %}
            </div>
        </div>
    </nav>

    <div class="container">
      <h2 class="text-center mb-5">🔥 SẢN PHẨM CỦA CHÚNG TÔI</h2>
        
        <h3 class="text-center text-warning mb-4">📂 ACC CÓ TÀI SẢN</h3>
        
        <div class="row g-4">

        <div class="row g-4">
            {% for sp in san_pham %}
            <div class="col-md-4 col-sm-6">
                <div class="card p-3 h-100">
                    {% if sp.hinh_anh %}
                    <img src="{{ sp.hinh_anh }}" class="anh-sp w-100 mb-3" alt="{{ sp.ten }}">
                    {% else %}
                    <div class="bg-secondary rounded mb-3 d-flex align-items-center justify-content-center" style="height: 180px;">
                        <span class="text-white-50">Hình ảnh GTA 5</span>
                    </div>
                    {% endif %}
                    
                    <h5 class="card-title">{{ sp.ten }}</h5>
                    <span class="badge badge-con-hang mb-2">{{ sp.trang_thai }}</span>
                    <p class="gia mb-3">{{ sp.gia }}</p>
                    <a href="/chi-tiet/{{ sp.id }}" class="btn btn-warning w-100 text-dark fw-bold">Xem Chi Tiết</a>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
'''

chi_tiet_html = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>{{ acc.ten }}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); min-height: 100vh; color: white;}
        .anh-lon {max-width: 100%; width: 100%; border-radius: 12px; margin: 15px 0; display: block;}
        .gia {color: #f59e0b; font-weight: bold; font-size: 32px;}
        .btn-mua {background: #f59e0b; border: none; font-weight: bold;}
        .btn-mua:hover {background: #d97706;}
        .anh-container {max-width: 600px; margin: 0 auto;}
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark mb-5">
        <div class="container">
            <a class="navbar-brand" href="/">← Quay lại Shop</a>
        </div>
    </nav>

    <div class="container">
        <div class="row">
            <div class="col-md-6">
                <div class="anh-container">
                    {% if acc.hinh_anh %}
                    <img src="{{ acc.hinh_anh }}" class="anh-lon" alt="{{ acc.ten }}">
                    {% endif %}
                    {% if acc.hinh_anh2 %}
                    <img src="{{ acc.hinh_anh2 }}" class="anh-lon" alt="{{ acc.ten }}">
                    {% endif %}
                    {% if acc.hinh_anh3 %}
                    <img src="{{ acc.hinh_anh3 }}" class="anh-lon" alt="{{ acc.ten }}">
                    {% endif %}
                    {% if acc.hinh_anh4 %}
                    <img src="{{ acc.hinh_anh4 }}" class="anh-lon" alt="{{ acc.ten }}">
                    {% endif %}
                    {% if acc.hinh_anh5 %}
                    <img src="{{ acc.hinh_anh5 }}" class="anh-lon" alt="{{ acc.ten }}">
                    {% endif %}
                </div>
            </div>
            <div class="col-md-6">
                <h2 class="mb-3">{{ acc.ten }}</h2>
                <span class="badge bg-success mb-3">{{ acc.trang_thai }}</span>
                <p class="gia mb-4">{{ acc.gia }}</p>
                
                <h5 class="mb-2">📋 Thông tin:</h5>
                <pre style="white-space: pre-line; font-family: inherit; font-size: 16px; line-height: 1.8;">{{ acc.mo_ta }}</pre>
                
                <button class="btn btn-mua btn-lg w-100 mt-4">🛒 Mua Ngay</button>
            </div>
        </div>
    </div>
</body>
</html>
'''

if __name__ == '__main__':
    app.run(debug=True)
