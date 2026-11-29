from cadquery import cq

def create_object():
    # Create the first hexagon
    obj = (cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723))

    # Create the second hexagon on top of the first one, rotated by 10 degrees
    obj = obj.union(cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778).translate((0, 0, 0.249723)))

    # Create the third hexagon on top of the second one, rotated by 20 degrees
    obj = obj.union(cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889).translate((0, 0, 0.249723 + 0.199778)))

    # Create a triangle on top of the third hexagon, rotated by 30 degrees
    # Calculate the side length of the triangle using the formula: side_length = effective_radius * sqrt(3)
    triangle_side_length = 0.228054 * (3 ** 0.5)
    obj = obj.union(cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, triangle_side_length).extrude(0.079911).translate((0, 0, 0.249723 + 0.199778 + 0.099889)))

    return obj

obj = create_object()
result = obj.val().exportStl("CoT.stl")