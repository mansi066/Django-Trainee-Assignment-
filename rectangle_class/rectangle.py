class Rectangle:
    def __init__(self, length: int, width: int):
        
        # Type validation
        if not isinstance(length, int):
            raise TypeError(f"length must be int, got {type(length).__name__}")
        if not isinstance(width, int):
            raise TypeError(f"width must be int, got {type(width).__name__}")
        
        # Value validation
        if length <= 0:
            raise ValueError(f"length must be positive, got {length}")
        if width <= 0:
            raise ValueError(f"width must be positive, got {width}")
        
        self.length = length
        self.width = width
    
    def __iter__(self):
       
        yield {'length': self.length}
        yield {'width': self.width}
    
    def __repr__(self):
        return f"Rectangle(length={self.length}, width={self.width})"
    
    def area(self):
        """Calculate the area of the rectangle"""
        return self.length * self.width
    
    def perimeter(self):
        """Calculate the perimeter of the rectangle"""
        return 2 * (self.length + self.width)


if __name__ == "__main__":
    print("=" * 50)
    print("TESTING RECTANGLE CLASS")
    print("=" * 50)
    
    # Test 1: Basic functionality
    print("\nTest 1: Basic iteration")
    rect1 = Rectangle(length=10, width=5)
    expected = [{'length': 10}, {'width': 5}]
    result = list(rect1)
    print(f"Expected: {expected}")
    print(f"Result: {result}")
    assert result == expected, "Test 1 failed"
    print(" Test 1 passed")
    
    # Test 2: Different values
    print("\nTest 2: Different values")
    rect2 = Rectangle(length=7, width=3)
    for i, item in enumerate(rect2):
        if i == 0:
            assert item == {'length': 7}, "First item should be length"
            print(f"First iteration: {item}")
        else:
            assert item == {'width': 3}, "Second item should be width"
            print(f"Second iteration: {item}")
    print("Test 2 passed")
    
    # Test 3: Type validation
    print("\nTest 3: Type validation")
    try:
        rect3 = Rectangle(length="10", width=5)
        print(" Should have raised TypeError")
    except TypeError as e:
        print(f" Correctly raised TypeError: {e}")
    
    # Test 4: Value validation
    print("\nTest 4: Value validation")
    try:
        rect4 = Rectangle(length=-5, width=10)
        print(" Should have raised ValueError")
    except ValueError as e:
        print(f" Correctly raised ValueError: {e}")
    
    # Test 5: Additional methods
    print("\nTest 5: Area and perimeter methods")
    rect5 = Rectangle(length=4, width=6)
    print(f"Rectangle: {rect5}")
    print(f"Area: {rect5.area()} (expected: 24)")
    print(f"Perimeter: {rect5.perimeter()} (expected: 20)")
    assert rect5.area() == 24, "Area calculation incorrect"
    assert rect5.perimeter() == 20, "Perimeter calculation incorrect"
    print("Test 5 passed")
    
    # Test 6: Unpacking
    print("\nTest 6: Unpacking rectangle")
    rect6 = Rectangle(length=12, width=8)
    length_dict, width_dict = rect6
    print(f"Unpacked: {length_dict}, {width_dict}")
    assert length_dict == {'length': 12}, "Unpacking failed for length"
    assert width_dict == {'width': 8}, "Unpacking failed for width"
    print("Test 6 passed")
    
    # Test 7: Using in loops
    print("\nTest 7: Using in different loop constructs")
    rect7 = Rectangle(length=3, width=9)
    items = []
    for item in rect7:
        items.append(item)
    print(f"Loop result: {items}")
    assert items == [{'length': 3}, {'width': 9}], "Loop iteration failed"
    print("Test 7 passed")
    
    print("\n" + "=" * 50)
    print("ALL TESTS PASSED!")
    print("=" * 50)
    
    # Demonstration
    print("\n" + "=" * 50)
    print("DEMONSTRATION")
    print("=" * 50)
    rect_demo = Rectangle(length=25, width=10)
    print(f"Rectangle created: length={rect_demo.length}, width={rect_demo.width}")
    print("\nIterating over rectangle:")
    for item in rect_demo:
        print(f"  {item}")