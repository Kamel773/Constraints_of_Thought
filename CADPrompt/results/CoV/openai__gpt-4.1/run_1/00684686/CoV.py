import cadquery as cq

plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = 0.12897
hole_width = plate_width / 4
hole_clearance = 0.005463

# Step 1: Base plate
result = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_height)

# Step 2: Calculate hole center
y = -plate_width/2 + hole_clearance + hole_width/2
x = 0

# Step 3: Cut the hole (need to use cutBlind in the correct context)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(x, y).rect(hole_length, hole_width).cutBlind(-plate_height)

# Step 4: Translate
result = result.translate((-0.050509, -0.014477, 0.286873))

# Step 5: Export STL
cq.exporters.export(result, 'CoV.stl')