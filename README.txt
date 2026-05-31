This project features a complete Tetris simulation environment and a genetic optimization engine designed to discover highly efficient gameplay strategies.

Board Representation: The Tetris grid is modeled as a 200-character string corresponding to a standard 10x20 layout.

State tracking: The simulator tracks real-time block heights across columns, identifies internal holes, monitors deep pits, and computes line clearances.

Piece Operations: The logic computes valid orientations, processes rotations, and generates every possible landing state for a given piece.

Evaluation Metrics:

The underlying AI decides where to drop a piece by scoring every valid placement option against a set of heuristic criteria:

Total height of the grid

Number of completely enclosed holes

Number of open vertical pits

Column-to-column surface roughness (height variation)

Number of lines cleared by the move

AI Training Mechanics

The AI uses an evolutionary algorithm to fine-tune the importance weights given to each evaluation metric.

Initialization: The script spawns an initial generation of random coefficient arrays, with each array acting as an individual strategy.

Evaluation: Every strategy plays automated games to measure its lifetime score and survivability.

Selection: A tournament selection process isolates the best-performing parameter configurations to serve as parents.

Crossover & Mutation: Parent configurations swap genetic sequences and undergo random variations to construct a newborn generation of refined strategies.

Iteration: The process loops indefinitely to continuously maximize game lengths and point yields over successive generations.

HOW TO RUN:

execute:

python "Tetris genetic algorithm runable.py" and follow the comand prompt instructions:

C (Continue): Proceeds to breed the next automated generation.

S (Save): Records the current generation's best coefficients into a local file named saved.txt.

W (Watch): Launches a step-by-step visual text simulation of a live match played by the highest-scoring strategy vector of that generation.

Other filed included are for testing purposes
