# โค้ดรูปหัวใจ (Heart Shape Code)

def draw_heart():
    """วาดรูปหัวใจด้วย ASCII Art"""
    heart = [
        "  ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️  ",
        " ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ",
        "❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️",
        "❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️",
        "❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️",
        " ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ",
        "  ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️  ",
        "   ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️   ",
        "    ❤️ ❤️ ❤️ ❤️ ❤️ ❤️    ",
        "     ❤️ ❤️ ❤️ ❤️ ❤️     ",
        "      ❤️ ❤️ ❤️ ❤️      ",
        "       ❤️ ❤️ ❤️       ",
        "        ❤️ ❤️        ",
        "         ❤️         "
    ]
    
    for line in heart:
        print(line)

def draw_heart_ascii():
    """วาดรูปหัวใจด้วย ASCII Characters"""
    heart_ascii = """
    *****     *****
   *     *   *     *
  *       * *       *
  *                 *
   *               *
    *             *
     *           *
      *         *
       *       *
        *     *
         *   *
          * *
           *
    """
    print(heart_ascii)

def draw_mathematical_heart():
    """วาดรูปหัวใจแบบคณิตศาสตร์"""
    import math
    
    print("Mathematical Heart Curve:")
    for y in range(20, -20, -1):
        line = ""
        for x in range(-20, 20):
            # สมการหัวใจทางคณิตศาสตร์
            # (x^2 + (y - |x|^0.5)^2)^2 <= 1
            nx = x / 10.0
            ny = y / 10.0
            
            # ใช้สูตรหัวใจแบบพาราเมตริก
            if ((nx**2 + (ny - abs(nx)**0.5)**2)**2) <= 1.8:
                line += "❤️ "
            else:
                line += "  "
        print(line)

if __name__ == "__main__":
    print("=== หัวใจ ASCII Art ===")
    draw_heart()
    
    print("\n=== หัวใจแบบ ASCII Characters ===")
    draw_heart_ascii()
    
    print("\n=== หัวใจแบบคณิตศาสตร์ ===")
    draw_mathematical_heart()
