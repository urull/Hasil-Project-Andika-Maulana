<?php
$host = "localhost";
$user = "root";
$pass = "";
$db = "uprakxi";

$koneksi = mysqli_connect($host, $user, $pass, $db);
if (!$koneksi) die("Tidak Bisa Terkoneksi");

$ID = $Nama_Anggota = $Jabatan = $Partai = $Gaji_Pokok = $Tunjangan_Rumah = $Tunjangan_Jabatan = $Tunjangan_Transportasi = "";
$op = isset($_GET['op']) ? $_GET['op'] : "";

if ($op == 'edit') {
    $ID = $_GET['id'];
    $r1 = mysqli_fetch_array(mysqli_query($koneksi, "SELECT * FROM gajidpr WHERE id='$ID'"));
    if ($r1) {
        $Nama_Anggota = $r1['nama_anggota'];
        $Jabatan = $r1['jabatan'];
        $Partai = $r1['partai'];
        $Gaji_Pokok = $r1['gaji_pokok'];
        $Tunjangan_Rumah = $r1['tunjangan_rumah'];
        $Tunjangan_Jabatan = $r1['tunjangan_jabatan'];
        $Tunjangan_Transportasi = $r1['tunjangan_transportasi'];
    }
}

if ($op == 'delete') {
    $ID = $_GET['id'];
    mysqli_query($koneksi, "DELETE FROM gajidpr WHERE id='$ID'");
    header("Location:index.php");
    exit();
}

if (isset($_POST['save'])) {
    extract($_POST);
    $sql = $op == 'edit' 
        ? "UPDATE gajidpr SET nama_anggota='$nama_anggota', jabatan='$jabatan', partai='$partai', gaji_pokok='$gaji_pokok', tunjangan_rumah='$tunjangan_rumah', tunjangan_jabatan='$tunjangan_jabatan', tunjangan_transportasi='$tunjangan_transportasi' WHERE id='$id'"
        : "INSERT INTO gajidpr (id, nama_anggota, jabatan, partai, gaji_pokok, tunjangan_rumah, tunjangan_jabatan, tunjangan_transportasi) VALUES ('$id', '$nama_anggota', '$jabatan', '$partai', '$gaji_pokok', '$tunjangan_rumah', '$tunjangan_jabatan', '$tunjangan_transportasi')";
    mysqli_query($koneksi, $sql);
    header("Location:index.php");
    exit();
}
?>
<!DOCTYPE html>
<html>
<head>
    <title>CRUD Gaji DPR</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
    <style>
    body { 
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* Latar belakang gradasi ungu biru dengan arah 135° */
        min-height: 100vh; /* Tinggi minimal 1 layar penuh */
        padding: 20px 0; /* Memberi jarak atas & bawah dari tepi halaman */
    }

    .container { 
        max-width: 1000px; /* Membatasi lebar kontainer agar tidak terlalu melebar */
    }

    .card { 
        border: none; /* Menghilangkan border default */
        border-radius: 12px; /* Sudut kartu dibuat membulat */
        transition: all 0.3s; /* Memberi animasi halus ketika hover */
    }

    .card:hover { 
        box-shadow: 0 15px 40px rgba(0,0,0,0.2); /* Efek bayangan besar saat card di-hover */
    }

    .card-header { 
        border-radius: 12px 12px 0 0 !important; /* Membuat bagian header card bulat di bagian atas */
        font-weight: 600; /* Teks header dibuat tebal */
        padding: 20px; /* Memberi ruang dalam agar tidak terlalu rapat */
    }

    .form-label { 
        font-weight: 600; /* Label form dibuat tebal */
        color: #555; /* Warna tulisan label abu gelap */
    }

    .form-control { 
        border-radius: 8px; /* Input form dibuat membulat */
        border: 2px solid #e0e0e0; /* Border input tebal dan berwarna abu */
        transition: all 0.3s; /* Efek animasi saat input difokuskan */
    }

    .form-control:focus { 
        border-color: #667eea; /* Warna border berubah jadi ungu biru saat input aktif */
        box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25); /* Efek glow lembut */
    }

    .btn { 
        border-radius: 8px; /* Membulatkan tombol */
        font-weight: 600; /* Teks tombol lebih tebal */
        transition: all 0.3s; /* Animasi hover tombol */
    }

    .btn:hover { 
        transform: translateY(-2px); /* Tombol naik sedikit saat hover */
        box-shadow: 0 5px 15px rgba(0,0,0,0.2); /* Menambah shadow pada tombol */
    }

    .btn-success { 
        background: #10b981; /* Warna hijau emerald */
        border: none; /* Menghilangkan border tombol */
    }
    .btn-success:hover { 
        background: #059669; /* Hijau lebih gelap saat hover */
    }

    .btn-warning { 
        background: #f59e0b; /* Warna oranye untuk tombol edit */
        border: none; /* Menghilangkan border */
        color: white; /* Teks tombol dibuat putih */
    }
    .btn-warning:hover { 
        background: #d97706; /* Warna lebih gelap ketika hover */
    }

    .btn-danger { 
        background: #ef4444; /* Merah modern */
        border: none; 
    }
    .btn-danger:hover { 
        background: #dc2626; /* Merah lebih gelap saat hover */
    }

    .btn-secondary { 
        background: #6b7280; /* Abu-abu modern */
        border: none; 
    }
    .btn-secondary:hover { 
        background: #4b5563; /* Abu lebih gelap saat hover */
    }

    .table thead th { 
        background: #667eea; /* Warna header tabel mengikuti tema */
        color: white; /* Teks putih */
        font-weight: 600; /* Teks lebih tebal */
        border: none; /* Menghapus border */
        padding: 15px; /* Ruang dalam lebih besar */
    }

    .table tbody td { 
        padding: 12px 15px; /* Jarak dalam sel tabel */
    }

    .table tbody tr:hover { 
        background: #f9fafb; /* Warna baris berubah saat di-hover */
    }

    .page-title { 
        color: white; /* Teks putih */
        font-weight: 700; /* Teks sangat tebal */
        margin-bottom: 30px; /* Jarak bawah 30px */
        text-align: center; /* Judul di tengah */
        font-size: 2rem; /* Ukuran font besar */
        text-shadow: 0 2px 4px rgba(0,0,0,0.2); /* Efek bayangan agar lebih mencolok */
    }

    .action-buttons { 
        display: flex; /* Menggunakan flexbox */
        gap: 5px; /* Jarak antar tombol 5px */
        justify-content: center; /* Posisi tombol di tengah */
    }

    .action-buttons .btn { 
        padding: 8px 12px; /* Ukuran tombol lebih kecil dari tombol utama */
        font-size: 0.875rem; /* Ukuran font sedikit lebih kecil */
    }
</style>

</head>
<body>
<div class="container py-4">
    <h1 class="page-title"><i class="bi bi-table"></i> Manajemen Gaji DPR</h1>

    <div class="card shadow mb-4">
        <div class="card-header bg-primary text-white">
            <h5 class="m-0"><i class="bi bi-plus-circle"></i> Form Input Gaji DPR</h5>
        </div>
        <div class="card-body">
            <form method="POST">
                <div class="row">
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-hash"></i> ID</label><input type="number" class="form-control" name="id" value="<?= $ID ?>" <?= $op == 'edit' ? 'readonly' : '' ?>></div>
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-person"></i> Nama Anggota</label><input type="text" class="form-control" name="nama_anggota" value="<?= $Nama_Anggota ?>" required></div>
                </div>
                <div class="row">
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-briefcase"></i> Jabatan</label><input type="text" class="form-control" name="jabatan" value="<?= $Jabatan ?>" required></div>
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-building"></i> Partai</label><input type="text" class="form-control" name="partai" value="<?= $Partai ?>" required></div>
                </div>
                <div class="row">
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-cash-coin"></i> Gaji Pokok</label><input type="number" class="form-control" name="gaji_pokok" value="<?= $Gaji_Pokok ?>" required></div>
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-house"></i> Tunjangan Rumah</label><input type="number" class="form-control" name="tunjangan_rumah" value="<?= $Tunjangan_Rumah ?>" required></div>
                </div>
                <div class="row">
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-star"></i> Tunjangan Jabatan</label><input type="number" class="form-control" name="tunjangan_jabatan" value="<?= $Tunjangan_Jabatan ?>" required></div>
                    <div class="col-md-6 mb-3"><label class="form-label"><i class="bi bi-car-front"></i> Tunjangan Transportasi</label><input type="number" class="form-control" name="tunjangan_transportasi" value="<?= $Tunjangan_Transportasi ?>" required></div>
                </div>
                <div class="d-flex gap-2">
                    <button type="submit" name="save" class="btn btn-success"><i class="bi bi-check-circle"></i> Simpan</button>
                    <a href="index.php" class="btn btn-secondary"><i class="bi bi-arrow-clockwise"></i> Reset</a>
                </div>
            </form>
        </div>
    </div>

    <div class="card shadow">
        <div class="card-header bg-dark text-white">
            <h5 class="m-0"><i class="bi bi-table"></i> Data Gaji DPR</h5>
        </div>
        <div class="table-responsive">
            <table class="table table-hover m-0">
                <thead>
                    <tr>
                        <th>ID</th><th>Nama</th><th>Jabatan</th><th>Partai</th><th>Gaji Pokok</th><th>Tunj. Rumah</th><th>Tunj. Jabatan</th><th>Tunj. Transportasi</th><th class="text-center">Aksi</th>
                    </tr>
                </thead>
                <tbody>
                    <?php
                    $q2 = mysqli_query($koneksi, "SELECT * FROM gajidpr ORDER BY id DESC");
                    while ($r2 = mysqli_fetch_array($q2)) {
                    ?>
                    <tr>
                        <td><span class="badge bg-primary"><?= $r2['id'] ?></span></td>
                        <td><?= $r2['nama_anggota'] ?></td>
                        <td><?= $r2['jabatan'] ?></td>
                        <td><?= $r2['partai'] ?></td>
                        <td>Rp <?= number_format($r2['gaji_pokok'], 0, ',', '.') ?></td>
                        <td>Rp <?= number_format($r2['tunjangan_rumah'], 0, ',', '.') ?></td>
                        <td>Rp <?= number_format($r2['tunjangan_jabatan'], 0, ',', '.') ?></td>
                        <td>Rp <?= number_format($r2['tunjangan_transportasi'], 0, ',', '.') ?></td>
                        <td>
                            <div class="action-buttons">
                                <a href="index.php?op=edit&id=<?= $r2['id'] ?>" class="btn btn-warning btn-sm"><i class="bi bi-pencil"></i></a>
                                <a onclick="return confirm('Hapus?')" href="index.php?op=delete&id=<?= $r2['id'] ?>" class="btn btn-danger btn-sm"><i class="bi bi-trash"></i></a>
                            </div>
                        </td>
                    </tr>
                    <?php } ?>
                </tbody>
            </table>
        </div>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
