import cadquery as cq

# Create the base cylinder
base_diameter = 0.567213
base_height = 0.5625
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the top tier
small_diameter = 0.266022
small_height = 0.1875

top = base.faces("+Z").workplane().circle(small_diameter / 2).extrude(small_height)

# Export the model to STL
result = top.val()
result.exportStl("ToT.stl")