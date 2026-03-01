# wind_paper.rpy
# Adds an ATL transform that makes text behave like a row of papers
# sitting on a table, with each character blown away in a random
# direction by the wind.

init python:
    # the module is already imported in atl_text_tag.rpy, but re-importing
    # here can't hurt and keeps the file self contained.
    import random

# transform parameters:
#   time   - how long the wind takes to carry each "paper" off-screen
#   xmax   - maximum horizontal distance the paper can travel
#   ymax   - maximum vertical distance the paper can travel
#   rot    - maximum rotation applied to the paper as it blows away
#
# usage example:
#    "This {atl=wind_paper~1.0~300~150~180}text{/atl} will fly away."
#    "This {wind=1.0~300~150~180}text{/wind} will fly away using the custom tag."
#
transform wind_paper(time=1.0, xmax=200, ymax=100, rot=360):
    # starting state: letter visible, no offset/rotation
    xoffset 0 yoffset 0 rotate 0 alpha 1
    pause 1.0
    # the actual "blow away" motion uses Python expressions for randomness
    linear time xoffset (random.uniform(-xmax, xmax)) yoffset (random.uniform(-ymax, ymax)) rotate (random.uniform(-rot, rot)) alpha 0

# variant where the wind blows "toward the user".  the motion is
# mainly in the z‑direction, which we fake by scaling the paper up while
# fading it out; a small random drift keeps it from looking too static.
# parameters:
#    time   - duration of the effect
#    xmax   - horizontal drift range (small)
#    ymax   - vertical drift range (small)
#    zoom   - maximum zoom factor applied to the letter
transform wind_paper_no_rotate(time=3.0, xmax=50, ymax=25, zoom=3.0):
    xoffset 0 yoffset 0 zoom 1.0 alpha 1
    pause 1.0
    linear time xoffset (random.uniform(-xmax, xmax)) yoffset (random.uniform(-ymax, ymax)) zoom (random.uniform(1.0, zoom)) alpha 0

# Custom text tag wrapping the ATL tag so writers can simply use {wind=...}
# and {wind_user=...} for the user‑direction version.
init python:
    def wind_tag(tag, argument, contents):
        """A lightweight wrapper that prepends the wind_paper transform to
        the argument list and forwards everything to :func:`atl_tag`.

        The argument format is the same as the ATL tag's transform list,
        e.g. ``1.0~300~150~180``. Offsets and holds may still be specified
        as a leading comma-separated value if desired:

            {wind=0.5,1.0~200~100~90}...
        """
        if argument.strip() == "":
            new_arg = "wind_paper"
        else:
            new_arg = f"wind_paper~{argument}"
        return atl_tag("atl", new_arg, contents)

    def wind_no_rotate_tag(tag, argument, contents):
        """Wrapper for :transform:`wind_paper_no_rotate`.

        Syntax mirrors :func:`wind_tag` but the parameters are for the
        ``wind_paper_no_rotate`` transform (``time~xmax~ymax~zoom``).
        """
        if argument.strip() == "":
            new_arg = "wind_paper_no_rotate"
        else:
            new_arg = f"wind_paper_no_rotate~{argument}"
        return atl_tag("atl", new_arg, contents)

    config.custom_text_tags["wind"] = wind_tag
    config.custom_text_tags["wind_no_rotate"] = wind_no_rotate_tag
