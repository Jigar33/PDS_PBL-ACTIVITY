# Function to calculate area of a rectangle

def calculate_area(width, height):
    """Calculates and returns the area of a rectangle."""
    
    area = width * height
    return area


# Calling the function with arguments

rectangle_width = 20
rectangle_height = 10

rectangle_area = calculate_area(rectangle_width, rectangle_height)

print(f"Rectangle Dimensions: {rectangle_width}x{rectangle_height}")
print(f"Calculated Area: {rectangle_area}")