# import numpy as np
# import matplotlib.pyplot as plt
# from restraunt_dataset import x_train, y_train

# #plt.scatter(x_train,y_train, marker="o",c="r")
# #plt.title("profit vs population per city")
# #plt.xlabel("Population of city in 10,000s")
# #plt.ylabel("Profit in $10,000")
# #plt.show()

# def compute_cost(x_train,y_train,w,b):
    
#     m=x_train.shape[0]
    
#     cost=0
    
#     f_wb=w*x_train+b
    
#     costl=(f_wb-y_train)**2
    
#     for i in range(m):
        
#         cost+=costl[i]
    
#     J_wb=cost/(2*m)
    
#     return J_wb

# #print(compute_cost(x_train,y_train,2,1))
# #print(compute_cost(x_train,y_train,0,0))


# def compute_gradient(x,y,w,b):
    
#     m=x.shape[0]
    
#     dJwb_b=(np.sum(w*x+b-y))/m
    
#     dJwb_w=(np.sum((w*x+b-y)*x))/m
    
#     return dJwb_b,dJwb_w

# #print(compute_gradient(x_train,y_train,2,1))

# def gradient_descent(x,y,w,b):
    
    
#     for i in range(3000):
       
#         J_wb=compute_cost(x,y,w,b)
#         dJwb_b,dJwb_w=compute_gradient(x,y,w,b)
        
#         temp_b=b-(0.01)*dJwb_b
#         temp_w=w-(0.01)*dJwb_w
#         b=temp_b
#         w=temp_w

#         print(f"w={w},b={b},cost={J_wb}")
#         print()

#     return w,b

# print(gradient_descent(x_train,y_train,0,0))    
# #     return w,b
        
        

# # def model(X):
    
# #     X=X/10000
# #     w,b=gradient_descent(x_train,y_train,0,0)

# #     Profit=w*X+b

# #     return Profit*10000 


# # print("-------------------------------------(.)-------------------------------------")
# # print()

# # print("~~THIS MODEL HELPS PREDECTING PROFIT FOR YOUR RESTRAUNT OVER A AREA WITH CERTAIN POPULATION~~")
# # print()

# # X=int(input("PLEASE ENTER THE POPULATION OF YOUR DESAIRED AREA:"))
# # print()
# # profit=model(X)

# # print(f"FOR AN AREA WITH POPULATION {X}") 
# # print()

# # print(f"THE PREDECTED PROFIT WOULD BE NEARLY {round(profit)}$")
# # print()

