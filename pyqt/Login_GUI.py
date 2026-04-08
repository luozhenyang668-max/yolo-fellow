# -*- coding: utf-8 -*-
import sys
import csv
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QTabWidget, QMessageBox

USER_FILE = "userInfo.csv"

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("用户登录")
        self.resize(400, 300)

        # 检查用户文件是否存在，不存在则创建
        self.init_user_file()

        # UI 布局
        layout = QVBoxLayout()

        # 使用 Tab 切换登录/注册
        tabs = QTabWidget()
        login_tab = self.create_login_tab()
        register_tab = self.create_register_tab()
        tabs.addTab(login_tab, "登录")
        tabs.addTab(register_tab, "注册")

        layout.addWidget(tabs)
        self.setLayout(layout)

    def init_user_file(self):
        if not os.path.exists(USER_FILE):
            with open(USER_FILE, 'w', encoding='utf-8', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["username", "password", "phone"])  # 表头

    def create_login_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()

        self.login_username_input = QLineEdit()
        self.login_username_input.setPlaceholderText("请输入用户名")
        self.login_password_input = QLineEdit()
        self.login_password_input.setPlaceholderText("请输入密码")
        self.login_password_input.setEchoMode(QLineEdit.Password)

        login_btn = QPushButton("登录")
        login_btn.clicked.connect(self.handle_login)

        layout.addWidget(QLabel("用户名："))
        layout.addWidget(self.login_username_input)
        layout.addWidget(QLabel("密码："))
        layout.addWidget(self.login_password_input)
        layout.addWidget(login_btn)

        widget.setLayout(layout)
        return widget

    def create_register_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()

        self.reg_username_input = QLineEdit()
        self.reg_username_input.setPlaceholderText("建议使用英文或数字")
        self.reg_password_input = QLineEdit()
        self.reg_password_input.setPlaceholderText("至少6位字符")
        self.reg_password_input.setEchoMode(QLineEdit.Password)
        self.reg_phone_input = QLineEdit()
        self.reg_phone_input.setPlaceholderText("用于找回密码等")

        register_btn = QPushButton("注册")
        register_btn.clicked.connect(self.handle_register)

        layout.addWidget(QLabel("用户名："))
        layout.addWidget(self.reg_username_input)
        layout.addWidget(QLabel("密码："))
        layout.addWidget(self.reg_password_input)
        layout.addWidget(QLabel("手机号："))
        layout.addWidget(self.reg_phone_input)
        layout.addWidget(register_btn)

        widget.setLayout(layout)
        return widget

    def handle_login(self):
        username = self.login_username_input.text().strip()
        password = self.login_password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "错误", "用户名和密码不能为空！")
            return

        users = []
        with open(USER_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                users.append(row)

        for user in users:
            if user['username'] == username and user['password'] == password:
                QMessageBox.information(self, "成功", f"欢迎回来，{username}！")
                self.accept()  # 关闭登录窗口
                return

        QMessageBox.warning(self, "失败", "用户名或密码错误！")

    def accept(self):
        self.close()
        self.open_main_window()

    def open_main_window(self):
        from PyQt5.QtCore import QTimer
        def create_main():
            try:
                from run_gui import MyForm
                self.main_window = MyForm(title='中药智能辨识系统', textBrowser_size=15)
                self.main_window.show()
            except Exception as e:
                QMessageBox.critical(self, "启动失败", f"无法打开主界面：\n{str(e)}")

        QTimer.singleShot(50, create_main)


    def handle_register(self):
        username = self.reg_username_input.text().strip()
        password = self.reg_password_input.text().strip()
        phone = self.reg_phone_input.text().strip()

        if not username or not password or not phone:
            QMessageBox.warning(self, "错误", "所有字段都必须填写！")
            return
        if len(password) < 6:
            QMessageBox.warning(self, "错误", "密码至少6位！")
            return
        if not phone.isdigit() or len(phone) != 11:
            QMessageBox.warning(self, "错误", "请输入正确的11位手机号！")
            return

        # 检查用户名是否已存在
        with open(USER_FILE, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] == username:
                    QMessageBox.warning(self, "错误", "该用户名已被注册！")
                    return

        # 写入新用户
        with open(USER_FILE, 'a', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([username, password, phone])

        QMessageBox.information(self, "成功", "注册成功，请登录！")
        self.reg_username_input.clear()
        self.reg_password_input.clear()
        self.reg_phone_input.clear()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    login = LoginWindow()
    login.show()
    sys.exit(app.exec_())
