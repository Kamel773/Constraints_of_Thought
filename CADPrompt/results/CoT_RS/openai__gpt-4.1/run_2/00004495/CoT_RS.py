import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714

# Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Create the inner hole
hollow_cyl = outer_cyl.faces(">Z").workplane().circle(inner_diameter / 2).cutThruAll()

# Export as STL
hollow_cyl.val().exportStl("CoT_RS.stl")