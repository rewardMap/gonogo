import json
import pathlib

from rewardgym.render.routines.passive_routines import InstructionRoutine
from rewardgym.render.stimuli import (
    draw_robot,
    fixation_cross,
    lose_cross,
    mid_stimuli,
    win_cross,
    zero_cross,
)
from rewardgym.render.stimulus_definitions import ImageDefinition, TextDefinition
from rewardgym.utils import NameCounter

instructions_path = (
    pathlib.Path(__file__).parent.resolve() / "assets" / "instructions_en.json"
)
instructions = json.loads(instructions_path.read_text())


def get_instructions():
    name = NameCounter()

    fix = fixation_cross()
    winning = win_cross()
    target = mid_stimuli(
        other_color="gray", shape="circle", probe=False, amount="", shape_dim=250
    )

    robot = draw_robot(
        height=450,
        width=450,
        body_color=(100, 250, 100),
        second_color=(100, 250, 100),
        button_color="gray",
    )

    robot_w = draw_robot(
        height=450,
        width=450,
        body_color="white",
        second_color="white",
        button_color="gray",
    )

    nothing = zero_cross(
        width=100, height=100, circle_radius_inner=10, circle_radius_outer=15
    )
    winning = win_cross(
        width=100, height=100, circle_radius_inner=10, circle_radius_outer=15
    )
    lose = lose_cross(
        width=100, height=100, circle_radius_inner=10, circle_radius_outer=15
    )


    part_0_0 = TextDefinition(
        name=name.name,
        text=instructions["0.0"],
        height=28,
        pos=(0, 150),
    )

    img_card = ImageDefinition(name=name.name, image=robot_w, pos=(0, -160), size=(200, 200))

    part_0 = InstructionRoutine(
        stimulus_definitions=[part_0_0, img_card],
        name="part_0"
    )

    part_0_1 = TextDefinition(
        name=name.name,
        text=instructions["0.1"],
        height=28,
        pos=(0, 100),
    )

    part_01 = InstructionRoutine(
        stimulus_definitions=[part_0_1],
        name="part_01"
    )


    part_1_0 = TextDefinition(
        name=name.name,
        text=instructions["1.0"],
        height=28,
        pos=(0, 200),
    )

    img_card = ImageDefinition(name=name.name, image=robot, pos=(0, 0), size=(350, 350))

    part_1 = InstructionRoutine(
        stimulus_definitions=[part_1_0, img_card],
        name="part_1"
    )

    part_2_0 = TextDefinition(
        name=name.name,
        text=instructions["2.0"],
        height=28,
        pos=(0, 150),
    )

    img_fix = ImageDefinition(name=name.name, image=fix, pos=(0, 0), size=fix.shape[:2])
    part_2 = InstructionRoutine(
        stimulus_definitions=[part_2_0, img_fix],
        name="part_2"
    )

    part_3_0 = TextDefinition(
        name=name.name,
        text=instructions["3.0"],
        height=28,
        pos=(0, 175),
    )

    img_fix = ImageDefinition(name=name.name, image=target, pos=(0, 0), size=target.shape[:2])

    part_3 = InstructionRoutine(
        stimulus_definitions=[part_3_0, img_fix],
        name="part_3"
    )

    start_pos = 280

    start_pos -= 65

    part_4_1 = TextDefinition(
        name=name.name,
        text=instructions["4.1"],
        height=28,
        pos=(0, start_pos),
    )

    start_pos -= 75
    img2 = ImageDefinition(
        name=name.name, image=winning, pos=(0, start_pos), size=winning.shape[:2]
    )

    start_pos -= 85

    part_4_2 = TextDefinition(
        name=name.name,
        text=instructions["4.2"],
        height=28,
        pos=(0, start_pos),
    )

    start_pos -= 65
    img3 = ImageDefinition(name=name.name, image=lose, pos=(0, start_pos), size=lose.shape[:2])

    start_pos -= 85
    part_4_3 = TextDefinition(
        name=name.name,
        text=instructions["4.3"],
        height=28,
        pos=(0, start_pos),
    )

    start_pos -= 65
    img4 = ImageDefinition(
        name=name.name, image=nothing, pos=(0, start_pos), size=nothing.shape[:2]
    )

    part_4 = InstructionRoutine(
        stimulus_definitions=[part_4_1, part_4_2, part_4_3, img2, img3, img4],
        name="part_4"
    )

    part_5_0 = TextDefinition(
        name=name.name,
        text=instructions["5.0"],
        height=28,
        alignText="center",
        pos=(0, 150),
    )

    img_fix = ImageDefinition(name=name.name, image=target, pos=(0, -150), size=target.shape[:2])

    part_5 = InstructionRoutine(
        stimulus_definitions=[part_5_0, img_fix],
        name="part_5"
    )


    return [part_0, part_01, part_1, part_2, part_3, part_4, part_5], instructions
