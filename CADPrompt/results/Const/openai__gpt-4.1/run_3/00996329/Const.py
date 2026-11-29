import cadquery as cq

# Step 1: Define the main parameters for the bracket
width = 0.333333
height = 0.083333
length = 0.666667  # 0.75 - height
leg_thickness = height  # For clarity, the bracket thickness is the same as the height
vert_leg_width = height  # The width of the vertical leg
vert_leg_length = width  # The length (height) of the vertical leg

# Step 2: Create the horizontal leg profile
profile_horiz_leg = cq.Workplane("XY").rect(width, length)
# Step 3: Create the vertical leg at the appropriate position
profile_vert_leg = (
    cq.Workplane("XY")
      .moveTo(-width/2 + vert_leg_width/2, length/2 - vert_leg_length/2)
      .rect(vert_leg_width, vert_leg_length)
)
# Step 4: Combine both profiles into a single workplane (so both wires are present and can be extruded)
profile_L = profile_horiz_leg.union(profile_vert_leg)

# Step 5: Extrude the profile to create the bracket
bracket = profile_L.extrude(leg_thickness)

# Step 6: Export the STL
bracket.val().exportStl("Const.stl")