1. Create a conda environment that will contain python 3:
```
conda create -n hw5 python=3.7
```

2. Activate the environment:
```
source activate hw5
```
or
```
conda activate hw5
```
3. Install the requirements into this conda environment
```
pip install -r requirements.txt
```

4. Allow your code to be able to see 'hw5'
```
cd <path_to_HW5>
$ pip install -e .
```