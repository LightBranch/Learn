import os

print("🎯 运行配置测试")
print(f"工作目录: {os.getcwd()}")
print(f"Python路径: {os.sys.executable}")

# 测试文件读写
with open("test_output.txt", "w") as f:
    f.write("运行配置成功！")

print("✅ 文件已创建：test_output.txt")
