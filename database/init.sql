
CREATE DATABASE IF NOT EXISTS taskmanagement;

USE taskmanagement;

CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status ENUM('Pending', 'In Progress', 'Completed')
        DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO tasks (title, description, status)
VALUES
('Learn Docker', 'Understand Docker containers and images', 'Pending'),
('Configure Nginx', 'Deploy Nginx as reverse proxy', 'In Progress'),
('Learn MySQL', 'Practice database integration', 'Completed');
