import cadquery as cq

# Parameters
total_length = 1.5  # Height of the cylinder
outer_diameter = 0.75
inner_diameter = 0.3125

# Create the outer cylinder (initially along Z)
cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_length)

# Hollow out the cylinder
tube = cyl.faces("<Z").workplane().circle(inner_diameter / 2).cutThruAll()

# Re-orient cylinder to horizontal (align along X axis)
tube = tube.rotate((0,0,0), (0,1,0), 90)

# Export as STL
tube.val().exportStl("CoT.stl")