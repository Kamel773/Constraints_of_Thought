import cadquery as cq

# Rectangle parameters
length = 0.25  # X-axis
width = 0.75   # Y-axis
height = 0.02  # Z-axis

# Cylinder parameters
dia = 0.07     # diameter
r = dia / 2
cyl_height = 0.04

# Placement parameters
# Place the two cylinders on one end (let's choose the -X end), next to each other along Y
# Offset the circles slightly in from the edge to avoid overhang
x_cyl = -length/2 + r + 0.01  # 0.01 units inset from the end
spacing = dia + 0.01  # minimal gap between cylinders

y_cyl1 = -spacing/2

y_cyl2 = spacing/2

# 1. Create the base rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Create two cylinders
cylinders = (
    cq.Workplane("XY")
    .workplane(offset=height) # place on top of base
    .pushPoints([
        (x_cyl, y_cyl1),
        (x_cyl, y_cyl2)
    ])
    .circle(r)
    .extrude(cyl_height)
)

# 3. Combine
result = base.union(cylinders)

# 4. Export
result.val().exportStl("ToT.stl")