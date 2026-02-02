
CREATE DATABASE `dragon_ball_tictactoe` DEFAULT CHARACTER SET 'utf8';
USE `dragon_ball_tictactoe`;

CREATE TABLE `users` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `name` text NOT NULL,
    `password_hash` text NOT NULL,
    PRIMARY KEY (`id`)
    ) ENGINE=InnoDB;
