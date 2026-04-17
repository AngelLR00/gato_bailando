"""
Detector de Manos con Gatito Bailando
======================================
Cuando la cámara detecta tus manos, aparece una ventana con un gatito bailando.
Presiona 'q' para salir del programa.
"""
import cv2
import mediapipe as mp
import os

# Esto nos dirá qué archivos hay dentro de la librería que Python encontró
print("Archivos en mediapipe:", os.listdir(mp.__path__[0]))

try:
    mp_hands = mp.solutions.hands
    print("¡Logramos acceder a solutions!")
except AttributeError:
    print("Sigue fallando. Intentando ruta alternativa...")
    from mediapipe.python.solutions import hands as mp_hands

# Inicializar MediaPipe para detección de manos
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Variables globales
cat_window_open = False
cap_cat = None
cat_video_path = "dancing_cat.mp4"

def show_cat_video():
    """Abrir y mostrar la ventana del gatito bailando centrada"""
    global cat_window_open, cap_cat
    
    if not cat_window_open:
        cap_cat = cv2.VideoCapture(cat_video_path)
        cat_window_open = True
        nombre_ventana = '🐱 Gatito Bailando!'
        cv2.namedWindow(nombre_ventana, cv2.WINDOW_NORMAL)
        
        # Definimos el tamaño (800x600 es un buen tamaño para 1080p)
        ancho_ventana = 800
        alto_ventana = 600
        cv2.resizeWindow(nombre_ventana, ancho_ventana, alto_ventana)
        
        # Cálculo para centrar en 1920x1080
        pos_x = int((1920 / 2) - (ancho_ventana / 2))
        pos_y = int((1080 / 2) - (alto_ventana / 2))
        cv2.moveWindow(nombre_ventana, pos_x, pos_y)
        
        print(f"¡Gatito centrado apareció! 🐱💃")

def hide_cat_video():
    """Cerrar la ventana del gatito"""
    global cat_window_open, cap_cat
    
    if cat_window_open:
        if cap_cat is not None:
            cap_cat.release()
        cv2.destroyWindow('🐱 Gatito Bailando!')
        cat_window_open = False
        print("Gatito desapareció... 😿")

def update_cat_frame():
    """Actualizar el frame del video del gatito (en loop)"""
    global cap_cat
    
    if cat_window_open and cap_cat is not None:
        ret, cat_frame = cap_cat.read()
        
        # Si llegamos al final del video, reiniciar
        if not ret:
            cap_cat.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret, cat_frame = cap_cat.read()
        
        if ret:
            # Redimensionar para que se vea mejor
            # Redimensionar para que se vea mejor
            height, width = cat_frame.shape[:2]
            new_width = 800  # <--- CAMBIA ESTO (estaba en 600)
            new_height = int(height * (new_width / width))
            cat_frame_resized = cv2.resize(cat_frame, (new_width, new_height))
            
            cv2.imshow('🐱 Gatito Bailando!', cat_frame_resized)

def main():
    """Función principal del detector de manos"""
    # Abrir la cámara
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: No se puede abrir la cámara")
        return
    
    print("🎥 Cámara iniciada")
    print("👋 Muestra tus manos para ver al gatito bailar!")
    print("Presiona 'q' para salir\n")
    
    while True:
        # Leer frame de la cámara
        ret, frame = cap.read()
        if not ret:
            print("❌ Error al leer el frame")
            break
        
        # Voltear la imagen horizontalmente para efecto espejo
        frame = cv2.flip(frame, 1)
        
        # Convertir BGR a RGB para MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Detectar manos
        results = hands.process(rgb_frame)
        
        # Variable para saber si hay manos detectadas
        hands_detected = False
        
        # Dibujar las manos detectadas
        if results.multi_hand_landmarks:
            hands_detected = True
            
            for hand_landmarks in results.multi_hand_landmarks:
                # Dibujar los puntos y conexiones de la mano
                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                    mp_drawing.DrawingSpec(color=(255, 0, 255), thickness=2)
                )
            
            # Mostrar texto en pantalla
            cv2.putText(frame, '¡Manos detectadas! 👋', (10, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, 'Muestra tus manos...', (10, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        # Mostrar u ocultar el gatito según detección
        if hands_detected:
            show_cat_video()
            update_cat_frame()
        else:
            hide_cat_video()
        
        # Mostrar la cámara
        cv2.imshow('Detector de Manos', frame)
        
        # Salir con 'q'
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("\n👋 ¡Hasta luego!")
            break
    
    # Limpiar
    cap.release()
    hide_cat_video()
    cv2.destroyAllWindows()
    hands.close()

if __name__ == "__main__":
    main()
