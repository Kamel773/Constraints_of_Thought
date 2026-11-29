import cadquery as cq
base_width = 0.767871
top_width = 1.04978
height = 0.576632
length = 0.012814
# Trapezoid profile: base is at bottom, top is at +height
b2 = base_width / 2
b1 = top_width / 2
h2 = height / 2
# Define points so that the width is along X, height along Y, and thickness along Z
points = [
    (-b2, -h2),  # Bottom left
    (b2, -h2),   # Bottom right
    (b1, h2),    # Top right
    (-b1, h2)    # Top left
]
profile = cq.Workplane("XY").polyline(points).close()
# Extrude along Z (length), so that length is thickness
solid = profile.extrude(length, both=True)
# Center the model on all axes (already centered in X and Y by construction), Z is centered by 'both=True'
result = solid
result.val().exportStl("MCTS_with_Const.stl")
