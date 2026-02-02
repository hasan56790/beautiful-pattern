# 🎨 Beautiful Turtle Patterns

A collection of stunning geometric patterns created using Python's built-in `turtle` graphics module. No external libraries required!

## ✨ Features

- **10 Unique Patterns**: From spirals and flowers to mandalas and hearts
- **No Dependencies**: Only uses Python's standard library
- **Interactive Interface**: Choose patterns from a menu
- **Vibrant Colors**: Custom color palettes included
- **Educational**: Great for learning Python graphics programming

## 📁 Project Structure

```
turtle-patterns/
├── turtle_patterns.py      # Main program file
├── README.md              # This file
└── requirements.txt       # No requirements needed!
```

## 🚀 Quick Start

1. **Clone or download** the project
2. **Run the program**:
   ```bash
   python turtle_patterns.py
   ```

3. **Follow the menu** to select patterns:
   ```
   ==================================================
   BEAUTIFUL TURTLE PATTERNS
   ==================================================
   Available patterns:
   1. Spiral Pattern
   2. Flower Pattern
   3. Mandala Pattern
   4. Star Pattern
   5. Nested Squares
   6. Circular Waves
   7. Sunburst Pattern
   8. Maze Pattern
   9. Heart Pattern
   10. Color Wheel
   ==================================================
   ```

## 🎯 Available Patterns

| # | Pattern Name | Description | Preview |
|---|--------------|-------------|---------|
| 1 | **Spiral Pattern** | Colorful expanding spiral with rainbow colors | ![Spiral](https://via.placeholder.com/100/FF0000/000000?text=🌀) |
| 2 | **Flower Pattern** | Beautiful flower with warm-colored petals | ![Flower](https://via.placeholder.com/100/FF7F00/000000?text=🌺) |
| 3 | **Mandala Pattern** | Intricate circular mandala design | ![Mandala](https://via.placeholder.com/100/FFFF00/000000?text=🕉️) |
| 4 | **Star Pattern** | Geometric stars arranged in a circle | ![Stars](https://via.placeholder.com/100/00FF00/000000?text=⭐) |
| 5 | **Nested Squares** | Concentric squares creating depth effect | ![Squares](https://via.placeholder.com/100/0000FF/000000?text=⬜) |
| 6 | **Circular Waves** | Concentric circles creating wave effect | ![Waves](https://via.placeholder.com/100/4B0082/000000?text=🌊) |
| 7 | **Sunburst Pattern** | Radiating lines from a central sun | ![Sunburst](https://via.placeholder.com/100/9400D3/000000?text=☀️) |
| 8 | **Maze Pattern** | Square spiral maze-like pattern | ![Maze](https://via.placeholder.com/100/FF4500/000000?text=🧩) |
| 9 | **Heart Pattern** | Pink heart with "LOVE" text | ![Heart](https://via.placeholder.com/100/FF1493/000000?text=❤️) |
| 10| **Color Wheel** | Rainbow color wheel with segments | ![Wheel](https://via.placeholder.com/100/00FFFF/000000?text=🎡) |

## 🎨 Color Palettes

The program includes 4 beautiful color palettes:

1. **🌈 Rainbow**: Red, Orange, Yellow, Green, Blue, Indigo, Violet
2. **❄️ Cool**: Cyan, Light Blue, Dodger Blue, Cornflower Blue, Slate Blue, Dark Slate Blue
3. **🔥 Warm**: Orange Red, Dark Orange, Gold, Tomato, Deep Pink, Hot Pink, Light Pink
4. **🌎 Earth**: Saddle Brown, Sienna, Chocolate, Peru, Sandy Brown, Burlywood, Tan

## 🎮 Usage Examples

### View All Patterns
```
Enter pattern number (1-10) or 'all' to see all patterns: all
```
The program will display all patterns sequentially.

### View Specific Pattern
```
Enter pattern number (1-10) or 'all' to see all patterns: 3
```
Shows only the Mandala Pattern.

### Keyboard Controls
- **Enter**: Continue to next pattern
- **Ctrl+C**: Exit program gracefully

## 📋 Requirements

- **Python 3.x** (Tested on Python 3.6+)
- **Turtle Graphics Module** (Built into Python)

No additional packages required! 🎉

## 🔧 Customization

You can easily modify the patterns by editing these parameters:

```python
# Change colors
colors = ["red", "green", "blue"]  # Add your favorite colors

# Change pattern size
for i in range(150):  # Increase for more complexity
    t.forward(i)      # Adjust forward distance

# Change rotation
t.left(59)            # Try 61, 89, 91, 121 for different effects

# Change speed
t.speed(0)            # 0 = fastest, 1-10 = slower
```

## 🧪 Testing

The program has been tested on:
- ✅ Windows 10/11
- ✅ macOS
- ✅ Linux (Ubuntu)
- ✅ Online Python editors (Replit, Trinket)

## 🚨 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Turtle window doesn't appear** | Install Python with Tkinter support |
| **Pattern draws slowly** | Reduce complexity or increase `t.speed(0)` |
| **Colors don't display** | Some terminals don't support turtle graphics - try running in IDLE or PyCharm |
| **Window closes immediately** | Add `turtle.done()` at the end of script |

## 📚 Learning Resources

This project is excellent for learning:
- Python turtle graphics
- Geometry and mathematics in programming
- Color theory in code
- Loop structures and algorithms
- User interface design

## 🤝 Contributing

Want to add more patterns? Here's how:

1. Fork the repository
2. Add your pattern function
3. Add it to the patterns list
4. Submit a pull request

Pattern ideas welcome:
- 🌟 More geometric shapes
- 🎭 Optical illusions
- 🏙️ City skyline
- 🐦 Animal shapes
- 🌌 Space themes

## 📄 License

This project is open source and available under the **MIT License**.

## 🙏 Credits

Created with ❤️ using Python's Turtle Graphics

**Author**: [Mohd Hasan]  
**Inspired by**: Mathematical art and geometric patterns  
**Tools**: Python 3, Turtle Graphics

---

⭐ **Star this repo if you like the patterns!** ⭐

**Happy Coding!** 🐢✨
