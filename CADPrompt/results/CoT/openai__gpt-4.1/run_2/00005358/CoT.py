import cadquery as cq

# Parameters
total_height = 0.01463  # height of the ring
outer_diameter = 1.5    # outer diameter of the ring
inner_diameter = 1.45232  # inner diameter (hole)

# Step 1: Create a cylinder for the outer ring
ring = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Step 2: Cut inner hole
done = ring.faces("<Z").workplane().hole(inner_diameter)

# Step 3: Export as STL
done.val().exportStl("CoT.stl")