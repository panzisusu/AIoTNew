<?php
header('Content-Type: application/json; charset=utf-8');

$temperature = $_REQUEST['temperature'] ?? null;
$humidity = $_REQUEST['humidity'] ?? null;

if ($temperature === null || $humidity === null) {
    echo json_encode(['status' => 'error', 'message' => 'Missing temperature or humidity parameters']);
    exit;
}

try {
    $db = new PDO('sqlite:aiotdb.db');
    $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    $stmt = $db->prepare("INSERT INTO sensors (humidity, temperature) VALUES (:humidity, :temperature)");
    $stmt->bindValue(':humidity', round((float)$humidity, 1));
    $stmt->bindValue(':temperature', round((float)$temperature, 1));
    $stmt->execute();

    echo json_encode(['status' => 'success', 'id' => $db->lastInsertId()]);
} catch (Exception $e) {
    echo json_encode(['status' => 'error', 'message' => $e->getMessage()]);
}
?>
