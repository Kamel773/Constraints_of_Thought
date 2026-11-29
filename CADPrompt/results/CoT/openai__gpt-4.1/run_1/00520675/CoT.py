import cadquery as cq

# Step 1: Create a cylinder with height 0.6 units and diameter 1.5 units (radius 0.75)
cyl = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# The top face is the one with the highest Z value (">Z")
cyl = cyl.faces(">Z").shell(-0.075)

# Step 3: Translate so that the base is centered at the origin
# After extrusion, base is at z=0, so no translation needed for base at origin
# But if you want the *center* of the base at (0,0,0), this is already true
# If you want the *center* of the entire object at (0,0,0), then translate
# But per your prompt, the base should be at z=0 and centered on XY

# Step 4: Export to STL
cyl.val().exportStl("CoT.stl")