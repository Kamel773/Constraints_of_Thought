from cadquery import cq

# Create the table top
result = (cq.Workplane("XY")
          .rect(1.20302, 0.55872)
          .extrude(0.020134)
           )

# Create a leg
leg = (cq.Workplane("XY")
       .rect(0.060403, 0.060403)
       .extrude(0.75)
        )

# Create the four legs and position them at each corner of the table top
result = (result
          .faces("<Z")  # Select the bottom face of the table top
          .fillet(0.01)  # Fillet the edges of the table top for easier leg positioning
          .union(leg.translate((0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75)))  # Position the first leg at the first corner
          .union(leg.translate((0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75)))  # Position the second leg at the second corner
          .union(leg.translate((-0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75)))  # Position the third leg at the third corner
          .union(leg.translate((-0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75)))  # Position the fourth leg at the fourth corner
           )

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")