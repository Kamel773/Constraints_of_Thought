from cadquery import cq

def create_3d_object():
    # Create a sketch of a rectangle
    s = cq.Workplane("XY").rect(0.982759, 0.124138).extrude(0.827586)
    # Cut out two small rectangles from the bottom left and bottom right corners
    s = s - cq.Workplane("XY").rect(0.444828, 0.124138).translate((0, -0.124138/2)).extrude(0.827586)
    s = s - cq.Workplane("XY").rect(0.444828, 0.124138).translate((0.982759 - 0.444828, -0.124138/2)).extrude(0.827586)
    # Adjust the final object's position
    obj = s.translate((-(0.982759/2), -0.077586, 0))
    return obj

obj = create_3d_object()
obj.val().exportStl("ToT.stl")