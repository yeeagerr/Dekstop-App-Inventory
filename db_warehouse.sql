-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 04, 2025 at 02:37 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_warehouse`
--

-- --------------------------------------------------------

--
-- Table structure for table `barang`
--

CREATE TABLE `barang` (
  `id` int(11) NOT NULL,
  `kategori_id` int(11) NOT NULL,
  `kode_barang` varchar(50) NOT NULL,
  `nama_barang` varchar(150) NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `kondisi` varchar(50) DEFAULT NULL,
  `status` enum('TERSEDIA','DIPINJAM','RUSAK','HILANG','NONAKTIF') DEFAULT 'TERSEDIA',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `barang`
--

INSERT INTO `barang` (`id`, `kategori_id`, `kode_barang`, `nama_barang`, `deskripsi`, `kondisi`, `status`, `created_at`) VALUES
(1, 4, 'EL-001', 'Kabel Roll Panasonic', 'Kabel roll 10 meter', 'BARU', 'TERSEDIA', '2025-12-03 06:29:59'),
(2, 4, 'EL-002', 'Lampu LED Philips', 'Lampu 12 watt', 'BAIK', 'TERSEDIA', '2025-12-03 06:29:59'),
(3, 5, 'BOLA-001', 'Bola Futsal Adidas', 'Bola futsal ukuran 4', 'BAIK', 'DIPINJAM', '2025-12-03 06:29:59'),
(5, 9, 'PC-001', 'Laptop Lenovo ThinkPad', 'Core i5, 8GB RAM', 'BAIK', 'DIPINJAM', '2025-12-03 06:29:59'),
(6, 10, 'NET-001', 'Router TP-Link', 'Router wireless N', 'BAIK', 'TERSEDIA', '2025-12-03 06:29:59');

-- --------------------------------------------------------

--
-- Table structure for table `kategori`
--

CREATE TABLE `kategori` (
  `id` int(11) NOT NULL,
  `nama_kategori` varchar(100) NOT NULL,
  `kode_prefix` varchar(10) NOT NULL,
  `deskripsi` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `kategori`
--

INSERT INTO `kategori` (`id`, `nama_kategori`, `kode_prefix`, `deskripsi`) VALUES
(4, 'Elektrik', 'EL-', 'Barang elektrik'),
(5, 'Bola', 'BOLA-', 'Barang Bola'),
(8, 'jjytjfhd', 'hjg', 'Barang Bola'),
(9, 'Komputer', 'PC-', 'Perangkat komputer dan aksesoris'),
(10, 'Jaringan', 'JARJARWOWO', 'Perangkat jaringan'),
(12, 'TEST', 'TST', '');

-- --------------------------------------------------------

--
-- Table structure for table `log_barang`
--

CREATE TABLE `log_barang` (
  `id` int(11) NOT NULL,
  `barang_id` int(11) NOT NULL,
  `aksi` enum('TAMBAH','UBAH','PINJAM','KEMBALI','RUSAK','HILANG') NOT NULL,
  `tanggal` timestamp NOT NULL DEFAULT current_timestamp(),
  `kondisi` varchar(50) DEFAULT NULL,
  `keterangan` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `log_barang`
--

INSERT INTO `log_barang` (`id`, `barang_id`, `aksi`, `tanggal`, `kondisi`, `keterangan`) VALUES
(1, 1, 'TAMBAH', '2025-12-03 06:30:09', 'BARU', 'Barang baru masuk gudang'),
(2, 2, 'UBAH', '2025-12-03 06:30:09', 'BAIK', 'Pengecekan kondisi rutin'),
(3, 3, 'PINJAM', '2025-12-03 06:30:09', 'BAIK', 'Dipinjam oleh Budi'),
(4, 3, 'KEMBALI', '2025-12-03 06:30:09', 'BAIK', 'Dikembalikan tanpa kerusakan'),
(5, 5, 'PINJAM', '2025-12-03 06:30:09', 'BAIK', 'Laptop dipinjam untuk presentasi'),
(6, 5, 'HILANG', '2025-12-03 06:30:09', 'HILANG', 'Laptop hilang saat digunakan');

-- --------------------------------------------------------

--
-- Table structure for table `peminjaman`
--

CREATE TABLE `peminjaman` (
  `id` int(11) NOT NULL,
  `nama_peminjam` varchar(150) NOT NULL,
  `tanggal_pinjam` date NOT NULL,
  `tanggal_kembali` date DEFAULT NULL,
  `status` enum('DIPROSES','DIPINJAM','TERLAMBAT','SELESAI','DIBATALKAN') DEFAULT 'DIPINJAM',
  `keterangan` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `peminjaman`
--

INSERT INTO `peminjaman` (`id`, `nama_peminjam`, `tanggal_pinjam`, `tanggal_kembali`, `status`, `keterangan`, `created_at`) VALUES
(1, 'Budi Santoso', '2025-11-20', NULL, 'DIPINJAM', 'Keperluan rapat', '2025-12-03 06:30:03'),
(2, 'Siti Maemunah', '2025-11-18', '2025-11-19', 'SELESAI', 'Penggunaan kelas', '2025-12-03 06:30:03'),
(3, 'Rangga Saputra', '2025-11-15', NULL, 'TERLAMBAT', 'Belum dikembalikan', '2025-12-03 06:30:03'),
(4, 'Adi Wijaya', '2025-11-22', NULL, 'DIPROSES', 'Menunggu approval', '2025-12-03 06:30:03');

-- --------------------------------------------------------

--
-- Table structure for table `peminjaman_detail`
--

CREATE TABLE `peminjaman_detail` (
  `id` int(11) NOT NULL,
  `peminjaman_id` int(11) NOT NULL,
  `barang_id` int(11) NOT NULL,
  `status_pengembalian` enum('DIPINJAM','KEMBALI','RUSAK','HILANG') DEFAULT 'DIPINJAM',
  `kondisi_saat_pinjam` varchar(50) DEFAULT NULL,
  `kondisi_saat_kembali` varchar(50) DEFAULT NULL,
  `tanggal_kembali` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `peminjaman_detail`
--

INSERT INTO `peminjaman_detail` (`id`, `peminjaman_id`, `barang_id`, `status_pengembalian`, `kondisi_saat_pinjam`, `kondisi_saat_kembali`, `tanggal_kembali`) VALUES
(1, 1, 3, 'DIPINJAM', 'BAIK', NULL, NULL),
(2, 1, 5, 'DIPINJAM', 'BAIK', NULL, NULL),
(3, 2, 1, 'KEMBALI', 'BAIK', NULL, NULL),
(4, 3, 5, 'DIPINJAM', 'BAIK', NULL, NULL),
(5, 4, 2, 'DIPINJAM', 'BAIK', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `fullname` varchar(150) DEFAULT NULL,
  `email` varchar(150) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `fullname`, `email`, `created_at`) VALUES
(1, 'habibpro123', 'habib123', 'habib abdillah', 'habib@gmail.com', '2025-11-18 12:31:32'),
(2, 'asdasdsad', 'asdsadasdasd', 'asdsad sadasd', 'asasdasdsa@gmail.com', '2025-11-18 12:33:05'),
(3, 'dsadasdasd', 'sadsadsada', 'asdasdsad asdsadsa', 'dsad', '2025-11-18 12:33:45'),
(4, 'alexgaming123', 'alex12345', 'alex wingky', 'wingky@gmail.com', '2025-11-18 13:16:48'),
(5, 'asdasdasdasd', 'asdasdsad', 'asdas asdsadasd', 'sadasd@gmail.com', '2025-11-18 13:41:48'),
(6, 'admin', 'admin', 'admin admin', 'admin', '2025-11-28 01:16:19'),
(7, 'andiputra', 'andipass', 'Andi Putra', 'andi@gmail.com', '2025-12-03 06:30:12'),
(8, 'nurulazizah', 'nurul123', 'Nurul Azizah', 'nurul@gmail.com', '2025-12-03 06:30:12'),
(9, 'ridwansaputra', 'ridwan789', 'Ridwan Saputra', 'ridwan@gmail.com', '2025-12-03 06:30:12'),
(10, 'admin123', 'admin123', 'Administrator', 'admin@warehouse.com', '2025-12-03 06:30:12');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `barang`
--
ALTER TABLE `barang`
  ADD PRIMARY KEY (`id`),
  ADD KEY `kategori_id` (`kategori_id`);

--
-- Indexes for table `kategori`
--
ALTER TABLE `kategori`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nama_kategori` (`nama_kategori`),
  ADD UNIQUE KEY `kode_prefix` (`kode_prefix`);

--
-- Indexes for table `log_barang`
--
ALTER TABLE `log_barang`
  ADD PRIMARY KEY (`id`),
  ADD KEY `barang_id` (`barang_id`);

--
-- Indexes for table `peminjaman`
--
ALTER TABLE `peminjaman`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `peminjaman_detail`
--
ALTER TABLE `peminjaman_detail`
  ADD PRIMARY KEY (`id`),
  ADD KEY `peminjaman_id` (`peminjaman_id`),
  ADD KEY `barang_id` (`barang_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `barang`
--
ALTER TABLE `barang`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `kategori`
--
ALTER TABLE `kategori`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `log_barang`
--
ALTER TABLE `log_barang`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `peminjaman`
--
ALTER TABLE `peminjaman`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `peminjaman_detail`
--
ALTER TABLE `peminjaman_detail`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `barang`
--
ALTER TABLE `barang`
  ADD CONSTRAINT `barang_ibfk_1` FOREIGN KEY (`kategori_id`) REFERENCES `kategori` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `log_barang`
--
ALTER TABLE `log_barang`
  ADD CONSTRAINT `log_barang_ibfk_1` FOREIGN KEY (`barang_id`) REFERENCES `barang` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `peminjaman_detail`
--
ALTER TABLE `peminjaman_detail`
  ADD CONSTRAINT `peminjaman_detail_ibfk_1` FOREIGN KEY (`peminjaman_id`) REFERENCES `peminjaman` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `peminjaman_detail_ibfk_2` FOREIGN KEY (`barang_id`) REFERENCES `barang` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
