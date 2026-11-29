import cadquery as cq

# All dimensions in inches
inner_diameter = 0.70248
outer_diameter = 0.825
pipe_height = 0.75
flange_thickness = 0.01125

# 1. Sketch the inner circle on the XY plane
town = cq.Workplane("XY").circle(inner_diameter / 2)
# 2. Extrude the inner circle upward by the pipe height
pipe = town.extrude(pipe_height)

# 3. Sketch the outer flange on the XY plane (concentric with the pipe)
flange = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .extrude(flange_thickness)
)

# 4. Combine flange and pipe (union)
result = flange.union(pipe)

# 5. Hollow out the pipe by subtracting the inner core (the original pipe solid)
# (Actually, since the "pipe" extrusion is just the inner core, we need to hollow the flange)
# But as constructed, flange now has a solid core; so we cut the pipe from the flange.
# But since pipe and flange are already unioned, and the pipe is already the inner (solid),
# so now we need to hollow out the pipe (subtract a cylinder for the bore).

# Let's make the pipe as a hollow pipe from the start.
# Better approach: Make the flange as a ring, and make the pipe as a hollow tube.

# So, let's re-implement as follows:

pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(pipe_height)
)

flange = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(flange_thickness)
)

result = flange.union(pipe)

result.val().exportStl("MCTS.stl")