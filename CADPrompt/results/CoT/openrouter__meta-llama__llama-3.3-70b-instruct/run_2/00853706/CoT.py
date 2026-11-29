from cadquery import cq

def create_model():
    # Create the first hexagon
    hex1 = cq.Workplane('XY').polygon(6, 1.15342).extrude(0.249723)
    
    # Create the second hexagon on top of the first one, rotated by 10 degrees
    hex2 = (cq.Workplane('XY').transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778))
    
    # Create the third hexagon on top of the second one, rotated by 20 degrees
    hex3 = (cq.Workplane('XY').transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889))
    
    # Create a triangle with an effective radius of approximately 0.228054 units
    # We can use the formula for the radius of a triangle: r = s / (2 * sin(π/3)) where s is the side length
    # So, the side length of the triangle is s = 2 * r * sin(π/3) = 2 * 0.228054 * sin(π/3)
    import math
    triangle_side_length = 2 * 0.228054 * math.sin(math.pi/3)
    triangle = (cq.Workplane('XY').transformed(rotate=(0, 0, 30)).polygon(3, triangle_side_length).extrude(0.079911))
    
    # Combine all the shapes into one model, making sure they are stacked on top of each other
    model = hex1.union(hex2.translate((0, 0, 0.249723))).union(hex3.translate((0, 0, 0.249723 + 0.199778))).union(triangle.translate((0, 0, 0.249723 + 0.199778 + 0.099889)))
    return model

model = create_model()
result = model.val().exportStl("CoT.stl")