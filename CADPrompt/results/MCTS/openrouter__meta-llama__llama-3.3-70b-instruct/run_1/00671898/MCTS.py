from cadquery import cq

# Step 1: Sketch the 2D profile of the three connected triangles
profile = (cq.Sketch()
             .segment((0, 0), (0.20312, 0))
             .segment((0.20312, 0), (0.338188, 0.102138))
             .segment((0.338188, 0.102138), (0.338188 + (0.676776 - 0.338188) / 2, 0.059507))
             .segment((0.338188 + (0.676776 - 0.338188) /2, 059507), (0.338188 + (0.676776 - 0.338188) / 2, 0.135891))
             .segment((0.338188 + (0.676776 - 0.338188) /2, 0.135891), (0.338188 + (0.676776 - 0.338188), 0.05773))
             .segment((0.338188 + (0.676776 - 0.338188), 0.05773), (0.676776, 0.089704))
             .segment((0.676776, 089704), (0.676776, 0))
             .segment((0.676776, 0), (0, 0))
             .finalize())

# Step 2: Extrude the sketched 2D profile by 0.75 units
extruded_profile = profile.extrude(0.75)

# Step 3: Translate the extruded 3D object along the x-axis by -0.349931 units
translated_profile = extruded_profile.translate((-.349931, 0, 0))

# Step 4: Verify the dimensions and position of the 3D object and export to STL file
result = translated_profile.val().exportStl("MCTS.stl")