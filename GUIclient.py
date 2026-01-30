import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import resend
import threading

class ResendMailClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Resend 邮件发送客户端")
        self.root.geometry("700x700")
        self.root.resizable(True, True)
        
        # 设置样式
        self.setup_styles()
        
        # 创建主界面
        self.create_widgets()
        
    def setup_styles(self):
        """设置UI样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置标签样式
        style.configure('Header.TLabel', font=('Arial', 14, 'bold'))
        style.configure('Subheader.TLabel', font=('Arial', 11, 'bold'))
        
        # 配置按钮样式
        style.configure('Primary.TButton', font=('Arial', 10, 'bold'))
        style.configure('Secondary.TButton', font=('Arial', 10))
        
        # 配置框架样式
        style.configure('Card.TFrame', background='#f0f0f0', relief='raised', borderwidth=1)
        
    def create_widgets(self):
        """创建界面组件"""
        # 主容器
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(
            main_frame, 
            text="📧 Resend 邮件发送客户端", 
            style='Header.TLabel',
            foreground='#1a5fb4'
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = ttk.Label(
            main_frame, 
            text="美观版图形界面", 
            foreground='gray'
        )
        subtitle_label.pack(pady=(0, 20))
        
        # 配置卡片
        config_frame = ttk.LabelFrame(main_frame, text="配置", padding=15)
        config_frame.pack(fill=tk.X, pady=(0, 15))
        
        # API Key 输入
        ttk.Label(config_frame, text="Resend API Key:", style='Subheader.TLabel').grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.api_key_var = tk.StringVar(value="Your Resend API Key")
        api_key_entry = ttk.Entry(config_frame, textvariable=self.api_key_var, width=50, show="*")
        api_key_entry.grid(row=0, column=1, padx=(10, 0), pady=(0, 5))
        
        # 发件人信息
        ttk.Label(config_frame, text="发件人信息:", style='Subheader.TLabel').grid(row=1, column=0, sticky=tk.W, pady=(5, 5))
        
        # 发件人姓名
        ttk.Label(config_frame, text="发件人姓名:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.sender_name_var = tk.StringVar(value="Your name")
        ttk.Entry(config_frame, textvariable=self.sender_name_var, width=30).grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # 发件人邮箱
        ttk.Label(config_frame, text="发件人邮箱:").grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        self.sender_email_var = tk.StringVar(value="username@your-domain.xxx")
        ttk.Entry(config_frame, textvariable=self.sender_email_var, width=30).grid(row=3, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # 邮件内容卡片
        mail_frame = ttk.LabelFrame(main_frame, text="邮件内容", padding=15)
        mail_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # 收件人
        ttk.Label(mail_frame, text="收件人邮箱:", style='Subheader.TLabel').grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.receiver_var = tk.StringVar()
        ttk.Entry(mail_frame, textvariable=self.receiver_var, width=50).grid(row=0, column=1, padx=(10, 0), pady=(0, 10))
        
        # 主题
        ttk.Label(mail_frame, text="邮件主题:", style='Subheader.TLabel').grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.subject_var = tk.StringVar()
        ttk.Entry(mail_frame, textvariable=self.subject_var, width=50).grid(row=1, column=1, padx=(10, 0), pady=(0, 10))
        
        # HTML内容
        ttk.Label(mail_frame, text="HTML内容:", style='Subheader.TLabel').grid(row=2, column=0, sticky=tk.NW, pady=(0, 5))
        
        # 创建HTML内容文本框和滚动条
        html_frame = ttk.Frame(mail_frame)
        html_frame.grid(row=2, column=1, padx=(10, 0), pady=(0, 10), sticky=tk.NSEW)
        
        # 配置网格权重使文本框可扩展
        mail_frame.grid_rowconfigure(2, weight=1)
        mail_frame.grid_columnconfigure(1, weight=1)
        html_frame.grid_rowconfigure(0, weight=1)
        html_frame.grid_columnconfigure(0, weight=1)
        
        self.html_text = scrolledtext.ScrolledText(
            html_frame, 
            width=50, 
            height=10,
            wrap=tk.WORD,
            font=('Consolas', 10)
        )
        self.html_text.grid(row=0, column=0, sticky=tk.NSEW)
        
        # 设置默认HTML内容
        default_html = """<h1>你好!</h1>
<p>这是一封测试邮件。</p>
<p>您可以使用HTML格式来自定义邮件内容。</p>
<ul>
  <li>项目1</li>
  <li>项目2</li>
  <li>项目3</li>
</ul>"""
        self.html_text.insert('1.0', default_html)
        
        # 提示标签
        tip_label = ttk.Label(
            mail_frame, 
            text="💡 提示: 您可以使用HTML标签来格式化邮件内容",
            foreground='gray',
            wraplength=400
        )
        tip_label.grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(5, 10))
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 预览按钮
        self.preview_btn = ttk.Button(
            button_frame, 
            text="📋 预览邮件", 
            command=self.preview_email,
            style='Secondary.TButton',
            width=15
        )
        self.preview_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # 发送按钮
        self.send_btn = ttk.Button(
            button_frame, 
            text="🚀 发送邮件", 
            command=self.send_email,
            style='Primary.TButton',
            width=15
        )
        self.send_btn.pack(side=tk.LEFT)
        
        # 状态标签
        self.status_label = ttk.Label(main_frame, text="就绪", foreground='green')
        self.status_label.pack()
        
    def preview_email(self):
        """预览邮件内容"""
        receiver = self.receiver_var.get().strip()
        subject = self.subject_var.get().strip()
        html_content = self.html_text.get('1.0', tk.END).strip()
        
        if not receiver:
            messagebox.showwarning("缺少信息", "请输入收件人邮箱")
            return
            
        if not subject:
            messagebox.showwarning("缺少信息", "请输入邮件主题")
            return
            
        if not html_content:
            messagebox.showwarning("缺少信息", "请输入邮件内容")
            return
            
        # 创建预览窗口
        preview_window = tk.Toplevel(self.root)
        preview_window.title("邮件预览")
        preview_window.geometry("600x500")
        
        # 预览内容框架
        preview_frame = ttk.Frame(preview_window, padding=15)
        preview_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        ttk.Label(
            preview_frame, 
            text="📋 邮件预览", 
            style='Header.TLabel',
            foreground='#1a5fb4'
        ).pack(pady=(0, 10))
        
        # 收件人信息
        info_frame = ttk.LabelFrame(preview_frame, text="邮件信息", padding=10)
        info_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(info_frame, text=f"收件人: {receiver}", font=('Arial', 10)).pack(anchor=tk.W)
        ttk.Label(info_frame, text=f"主题: {subject}", font=('Arial', 10)).pack(anchor=tk.W)
        
        # HTML内容预览
        content_frame = ttk.LabelFrame(preview_frame, text="HTML内容", padding=10)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # 使用只读文本框显示HTML内容
        html_preview = scrolledtext.ScrolledText(
            content_frame, 
            wrap=tk.WORD,
            font=('Consolas', 10)
        )
        html_preview.pack(fill=tk.BOTH, expand=True)
        html_preview.insert('1.0', html_content)
        html_preview.config(state=tk.DISABLED)
        
    def send_email(self):
        """发送邮件"""
        # 获取输入值
        api_key = self.api_key_var.get().strip()
        sender_name = self.sender_name_var.get().strip()
        sender_email = self.sender_email_var.get().strip()
        receiver = self.receiver_var.get().strip()
        subject = self.subject_var.get().strip()
        html_content = self.html_text.get('1.0', tk.END).strip()
        
        # 验证输入
        if not api_key or api_key == "Your Resend API Key":
            messagebox.showerror("配置错误", "请设置有效的 Resend API Key")
            return
            
        if not sender_name or not sender_email:
            messagebox.showerror("配置错误", "请设置发件人信息")
            return
            
        if not receiver:
            messagebox.showerror("缺少信息", "请输入收件人邮箱")
            return
            
        if not subject:
            messagebox.showerror("缺少信息", "请输入邮件主题")
            return
            
        if not html_content:
            messagebox.showerror("缺少信息", "请输入邮件内容")
            return
            
        # 确认发送
        confirm = messagebox.askyesno("确认发送", f"确定要发送邮件到 {receiver} 吗?")
        if not confirm:
            return
            
        # 禁用发送按钮，更新状态
        self.send_btn.config(state=tk.DISABLED, text="发送中...")
        self.preview_btn.config(state=tk.DISABLED)
        self.status_label.config(text="正在发送邮件...", foreground='blue')
        
        # 在新线程中发送邮件，避免界面冻结
        thread = threading.Thread(target=self.send_email_thread, args=(
            api_key, sender_name, sender_email, receiver, subject, html_content
        ))
        thread.daemon = True
        thread.start()
        
    def send_email_thread(self, api_key, sender_name, sender_email, receiver, subject, html_content):
        """在新线程中发送邮件"""
        try:
            # 设置API Key
            resend.api_key = api_key
            
            # 准备发送参数
            params = {
                "from": f"{sender_name} <{sender_email}>",
                "to": [receiver],
                "subject": subject,
                "html": html_content
            }
            
            # 发送邮件
            email = resend.Emails.send(params)
            
            # 在主线程中更新UI
            self.root.after(0, self.on_send_success, email)
            
        except Exception as e:
            # 在主线程中显示错误
            self.root.after(0, self.on_send_error, str(e))
            
    def on_send_success(self, email):
        """邮件发送成功回调"""
        self.send_btn.config(state=tk.NORMAL, text="🚀 发送邮件")
        self.preview_btn.config(state=tk.NORMAL)
        self.status_label.config(text="邮件发送成功!", foreground='green')
        
        # 显示成功消息
        messagebox.showinfo("发送成功", f"邮件已成功发送!\n\n响应: {email}")
        
    def on_send_error(self, error_msg):
        """邮件发送失败回调"""
        self.send_btn.config(state=tk.NORMAL, text="🚀 发送邮件")
        self.preview_btn.config(state=tk.NORMAL)
        self.status_label.config(text="发送失败", foreground='red')
        
        # 显示错误消息
        messagebox.showerror("发送失败", f"发送邮件时出错:\n\n{error_msg}")

def main():
    root = tk.Tk()
    app = ResendMailClient(root)
    root.mainloop()

if __name__ == "__main__":
    main()