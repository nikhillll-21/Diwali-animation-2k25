import cv2
import numpy as np
import imageio
import random
import os

# Output GIF
OUTPUT = "happy_diwali_with_diya.gif"

# Canvas size
WIDTH, HEIGHT = 800, 600
FRAMES = 100

# Random bright color for fireworks
def random_color():
    return tuple(np.random.randint(150, 255, 3).tolist())

def add_text(frame):
    """Add the festive text."""
    text = "!! Happy Diwali !!!"
    font = cv2.FONT_HERSHEY_DUPLEX
    cv2.putText(frame, text, (140, HEIGHT - 60), font, 2, (255, 215, 0), 5, cv2.LINE_AA)
    return frame

def draw_diya(frame, x, y, scale=1.0, flicker_intensity=1.0):
    """Draw a glowing diya (lamp)."""
    # Bowl
    bowl_color = (80, 40, 0)
    cv2.ellipse(frame, (x, y), (int(100*scale), int(50*scale)), 0, 0, 180, bowl_color, -1)
    cv2.ellipse(frame, (x, y), (int(100*scale), int(50*scale)), 0, 0, 180, (100, 60, 20), 3)

    # Wick
    wick_start = (x, y - int(45*scale))
    wick_end = (x, y - int(20*scale))
    cv2.line(frame, wick_start, wick_end, (30, 30, 30), int(4*scale))

    # Flame outer glow (changes slightly to flicker)
    outer_color = (0, int(120*flicker_intensity), int(255*flicker_intensity))
    inner_color = (0, int(180*flicker_intensity), 255)
    
    # Outer flame
    cv2.ellipse(frame, (x, y - int(55*scale)), (int(18*scale), int(40*scale*flicker_intensity)), 
                0, 0, 360, outer_color, -1)
    # Inner flame
    cv2.ellipse(frame, (x, y - int(60*scale)), (int(10*scale), int(25*scale*flicker_intensity)), 
                0, 0, 360, inner_color, -1)
    
    # Glow around flame (soft circle)
    overlay = frame.copy()
    glow_radius = int(60*scale*flicker_intensity)
    cv2.circle(overlay, (x, y - int(50*scale)), glow_radius, (0, 255, 255), -1)
    alpha = 0.15
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

def generate_fireworks_and_diya():
    frames = []
    fireworks = []

    for i in range(6):
        x = random.randint(100, WIDTH - 100)
        y = random.randint(100, HEIGHT // 2)
        color = random_color()
        fireworks.append((x, y, color))

    for frame_num in range(FRAMES):
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

        # Draw fireworks
        for (x, y, color) in fireworks:
            radius = int((frame_num % 25) * 8)
            if radius < 200:
                for _ in range(30):
                    angle = random.uniform(0, 2 * np.pi)
                    dist = random.uniform(radius - 10, radius)
                    fx = int(x + dist * np.cos(angle))
                    fy = int(y + dist * np.sin(angle))
                    if 0 <= fx < WIDTH and 0 <= fy < HEIGHT:
                        frame[fy, fx] = color
            else:
                if frame_num % 25 == 0:
                    x = random.randint(100, WIDTH - 100)
                    y = random.randint(100, HEIGHT // 2)
                    color = random_color()
                    fireworks.append((x, y, color))
                    fireworks = fireworks[-6:]

        # Flickering diya
        flicker = 0.9 + random.uniform(-0.2, 0.2)
        draw_diya(frame, WIDTH // 2, HEIGHT - 100, scale=1.0, flicker_intensity=flicker)

        # Text message
        frame = add_text(frame)
        frames.append(frame)

        # ---- SHOW LIVE ANIMATION ----
        cv2.imshow("Happy Diwali Animation 🪔", frame)
        if cv2.waitKey(30) & 0xFF == 27:  # Press ESC to exit early
            break

    cv2.destroyAllWindows()
    return frames

def save_gif(frames):
    imageio.mimsave(OUTPUT, [cv2.cvtColor(f, cv2.COLOR_BGR2RGB) for f in frames], fps=10)
    print(f"🎆 Animation saved as {OUTPUT}")

if __name__ == "__main__":
    print("Generating Diwali fireworks + diya animation... please wait 🪔")
    frames = generate_fireworks_and_diya()
    save_gif(frames)
    print("Done! Open 'happy_diwali_with_diya.gif' to enjoy your festive animation 🎇")
