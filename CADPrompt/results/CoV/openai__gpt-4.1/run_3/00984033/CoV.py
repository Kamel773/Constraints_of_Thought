import cadquery as cq

plate_length = 1.5
plate_height = 0.546823
plate_thickness = 0.017559
hole_dia = 0.301003
hole_rad = hole_dia / 2
hole_from_left = 0.446488
hole_from_top = 0.050167
hole_spacing = hole_dia + hole_from_top

# Step 1: Create base plate
result = cq.Workplane('XY').box(plate_length, plate_height, plate_thickness)

# Step 2: Calculate hole positions
hole_y = (plate_height / 2) - hole_from_top  # Distance from center up
hole_centers = [
    ((-plate_length / 2) + hole_from_left + i * hole_spacing, hole_y)
    for i in range(3)
]

# Step 3: Cut holes
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints(hole_centers).hole(hole_dia)

# Step 4: Rotate 180 deg around Z
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Step 5: Export
result.val().exportStl('CoV.stl')