import pandas as pd

def arr_count(arr):
    k = len(arr)
    for i in range(k):
        for j in range(k):
            if i > j:
                arr[i][j] = 1 / arr[j][i]
    return arr

def division_by_sum(arr):
    k = len(arr)
    sum_arr = [0 for i in range(k)]
    for i in range(k):
        s = 0
        for j in range(k):
            s += arr[j][i]
        sum_arr[i] = s
    for i in range(k):
        for j in range(k):
            arr[j][i] /= sum_arr[i]
    return arr

def avg_weights(arr):
    k = len(arr)
    weight = [0 for i in range(k)]
    for i in range(k):
        avg = 0
        for j in range(k):
            avg += arr[i][j]
        avg /= k
        weight[i] = avg
    return weight



#зарплата, рабочее время, премии, корпоративы, рабочие условия
arr_cr = [[1, 2, 5, 0.2, 0.5],
          [0, 1, 4, 7, 2],
          [0, 0, 1, 3, 9],
          [0, 0, 0, 1, 4],
          [0, 0, 0, 0, 1]
          ]
arr_count(arr_cr)

#зарплата
arr1 = [[1, 3, 0.2],
        [0, 1, 6],
        [0, 0, 1]
        ]
arr_count(arr1)

#рабочее время
arr2 = [[1, 0.2, 0.5],
        [0, 1, 0.5],
        [0, 0, 1]
        ]
arr_count(arr2)

#премии
arr3 = [[1, 1/7, 1/4],
        [0, 1, 6],
        [0, 0, 1]
        ]
arr_count(arr2)

#корпоративы
arr4 = [[1, 8, 0.5],
        [0, 1, 9],
        [0, 0, 1]
        ]
arr_count(arr4)

#рабочие условия
arr5 = [[1, 1/9, 1/4],
        [0, 1, 1/6],
        [0, 0, 1]
        ]
arr_count(arr5)

division_by_sum(arr_cr)
division_by_sum(arr1)
division_by_sum(arr2)
division_by_sum(arr3)
division_by_sum(arr4)
division_by_sum(arr5)

weight_cr = avg_weights(arr_cr)
weight1 = avg_weights(arr1)
weight2 = avg_weights(arr2)
weight3 = avg_weights(arr3)
weight4 = avg_weights(arr4)
weight5 = avg_weights(arr5)

data = {
    0 : weight1,
    1 : weight2,
    2 : weight3,
    3 : weight4,
    4 : weight5
}
A = pd.DataFrame(data)
B = pd.DataFrame(weight_cr)
res = A.dot(B)
print(res)