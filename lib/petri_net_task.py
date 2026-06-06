import snakes.plugins
snakes.plugins.load("gv", "snakes.nets", "nets")

from nets import (
    PetriNet,
    Place,
    Transition,
    Variable,
    Expression,
    tInteger,
    tTuple
)

def create_petrinet():
    net = PetriNet("RaceConditionWithLock")

    # =====================
    # PLACES
    # =====================

    net.add_place(Place(
        "Filesystem",
        [("file1.txt", "initial text")],
        tTuple
    ))

    net.add_place(Place(
        "Program_wants_to_read",
        [1, 2],
        tInteger
    ))

    net.add_place(Place(
        "Program_has_read",
        [],
        tTuple
    ))

    net.add_place(Place(
        "Program_has_written",
        [],
        tInteger
    ))

    # Mutex: 1 = free
    net.add_place(Place(
        "FileLock",
        [1],
        tInteger
    ))

    # =====================
    # TRANSITIONS
    # =====================

    read_file = Transition(
        "ReadFile",
        Expression("lock == 1")
    )

    write_file = Transition(
        "WriteFile",
        Expression("lock == 0 and pid_and_file[1][0] == file[0]")
    )

    net.add_transition(read_file)
    net.add_transition(write_file)

    transitions = [read_file, write_file]

    # =====================
    # READ FILE (acquire lock)
    # =====================

    net.add_input("Program_wants_to_read", "ReadFile", Variable("pid"))
    net.add_input("Filesystem", "ReadFile", Variable("file"))
    net.add_input("FileLock", "ReadFile", Variable("lock"))

    net.add_output(
        "Program_has_read",
        "ReadFile",
        Expression("(pid, file)")
    )

    net.add_output(
        "Filesystem",
        "ReadFile",
        Expression("file")
    )

    # lock → 0
    net.add_output(
        "FileLock",
        "ReadFile",
        Expression("0")
    )

    # =====================
    # WRITE FILE (release lock)
    # =====================

    net.add_input(
        "Program_has_read",
        "WriteFile",
        Variable("pid_and_file")
    )

    net.add_input(
        "Filesystem",
        "WriteFile",
        Variable("file")
    )

    net.add_input(
        "FileLock",
        "WriteFile",
        Variable("lock")
    )

    net.add_output(
        "Filesystem",
        "WriteFile",
        Expression(
            "(file[0], pid_and_file[1][1] + "
            "' [written by P' + str(pid_and_file[0]) + ']')"
        )
    )

    net.add_output(
        "Program_has_written",
        "WriteFile",
        Expression("pid_and_file[0]")
    )

    # unlock → 1
    net.add_output(
        "FileLock",
        "WriteFile",
        Expression("1")
    )

    return net, transitions
