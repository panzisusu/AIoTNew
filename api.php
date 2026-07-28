<?php
header('Content-Type: application/json; charset=utf-8');

try {
    $db = new PDO('sqlite:aiotdb.db');
    $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    $stmt = $db->query("SELECT id, humidity, temperature, time FROM sensors ORDER BY id DESC LIMIT 20");
    $data = $stmt->fetchAll(PDO::FETCH_ASSOC);

    echo json_encode(array_reverse($data));
} catch (Exception $e) {
    echo json_encode(['status' => 'error', 'message' => $e->getMessage()]);
}
?>
