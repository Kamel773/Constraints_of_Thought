import cadquery as cq

# Parameters
height = 0.75
outer_dia = 0.85714
inner_dia = 0.535714

# Step 1: Create the outer cylinder
outer_cyl = cq.Workplane('XY').circle(outer_dia / 2).extrude(height)

# Step 2: Create the inner hole (cut)
hollow_cyl = outer_cyl.faces('>Z').workplane().circle(inner_dia / 2).cutThruAll()

# Step 3: Export as STL
hollow_cyl.val().exportStl('CoT.stl')