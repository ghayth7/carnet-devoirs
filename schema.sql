CREATE DATABASE IF NOT EXISTS carnet_devoirs;
USE carnet_devoirs;

CREATE TABLE IF NOT EXISTS devoirs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    matiere VARCHAR(100) NOT NULL,
    titre VARCHAR(255) NOT NULL,
    date_limite DATE NULL,
    fait TINYINT DEFAULT 0
);
