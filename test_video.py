"""
Script de prueba rápida para verificar que el video del gatito funciona
Ejecuta esto para ver si el video se reproduce correctamente
"""

import cv2

# Intentar abrir el video
cap = cv2.VideoCapture("dancing_cat.mp4")

if not cap.isOpened():
    print("❌ Error: No se puede abrir el video dancing_cat.mp4")
    print("Asegúrate de que el archivo está en la misma carpeta")
    exit()

print("✅ Video encontrado!")
print("📹 Reproduciendo el video del gatito...")
print("Presiona 'q' para salir")

# Reproducir el video en loop
while True:
    ret, frame = cap.read()
    
    # Si llegamos al final, reiniciar
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue
    
    # Redimensionar para mejor visualización
    height, width = frame.shape[:2]
    new_width = 600
    new_height = int(height * (new_width / width))
    frame_resized = cv2.resize(frame, (new_width, new_height))
    
    cv2.imshow('Prueba - Gatito Bailando', frame_resized)
    
    # Salir con 'q'
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Prueba completada!")
