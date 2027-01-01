import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import barcode
from barcode.writer import ImageWriter
from PIL import Image, ImageTk

class CombinedApp:
    def __init__(self, root):
        self.root = root
        self.root.title("برنامج الباركود ومحول الشفافية الشامل")
        self.root.geometry("560x600")
        self.root.resizable(False, False)

        # إنشاء التبويبات (Tabs)
        self.tab_control = ttk.Notebook(root)
        
        self.tab_barcode = ttk.Frame(self.tab_control)
        self.tab_transparency = ttk.Frame(self.tab_control)
        
        self.tab_control.add(self.tab_barcode, text=" 📦 مولد الباركود (PNG) ")
        self.tab_control.add(self.tab_transparency, text=" 🖼️ محول الخلفية البيضاء لشفافة ")
        self.tab_control.pack(expand=1, fill="both")

        # بناء واجهتي التبويب
        self.setup_barcode_tab()
        self.setup_transparency_tab()

    # ==================== 1. قسم مولد الباركود ====================
    def setup_barcode_tab(self):
        # قسم البيانات
        frame_input = tk.LabelFrame(self.tab_barcode, text=" إعدادات الباركود ", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame_input.pack(fill="x", padx=15, pady=10)

        lbl_data = tk.Label(frame_input, text="النص / الرقم:", font=("Arial", 9, "bold"))
        lbl_data.grid(row=0, column=0, sticky="w", pady=5)

        self.entry_data = tk.Entry(frame_input, width=35, font=("Arial", 10))
        self.entry_data.grid(row=0, column=1, pady=5)
        self.entry_data.insert(0, "123456789012")

        lbl_type = tk.Label(frame_input, text="نوع الباركود:", font=("Arial", 9))
        lbl_type.grid(row=1, column=0, sticky="w", pady=5)

        self.combo_type = ttk.Combobox(frame_input, values=['code128', 'code39', 'ean13', 'upc', 'code128a', 'code128b'], width=33, state="readonly")
        self.combo_type.set('code128')
        self.combo_type.grid(row=1, column=1, pady=5)

        # قسم الأبعاد
        frame_dims = tk.LabelFrame(self.tab_barcode, text=" ضبط الأبعاد والسمك ", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame_dims.pack(fill="x", padx=15, pady=5)

        lbl_mw = tk.Label(frame_dims, text="سمك الخط (Width):", font=("Arial", 9))
        lbl_mw.grid(row=0, column=0, sticky="w", pady=3)
        self.entry_mod_width = tk.Entry(frame_dims, width=10)
        self.entry_mod_width.grid(row=0, column=1, sticky="w", pady=3)
        self.entry_mod_width.insert(0, "0.2")

        lbl_mh = tk.Label(frame_dims, text="الارتفاع (Height):", font=("Arial", 9))
        lbl_mh.grid(row=1, column=0, sticky="w", pady=3)
        self.entry_mod_height = tk.Entry(frame_dims, width=10)
        self.entry_mod_height.grid(row=1, column=1, sticky="w", pady=3)
        self.entry_mod_height.insert(0, "8.0")

        lbl_qz = tk.Label(frame_dims, text="الهامش (Margin):", font=("Arial", 9))
        lbl_qz.grid(row=2, column=0, sticky="w", pady=3)
        self.entry_quiet = tk.Entry(frame_dims, width=10)
        self.entry_quiet.grid(row=2, column=1, sticky="w", pady=3)
        self.entry_quiet.insert(0, "1.0")

        # أزرار
        frame_btn = tk.Frame(self.tab_barcode)
        frame_btn.pack(fill="x", padx=15, pady=5)

        btn_gen = tk.Button(frame_btn, text="معاينة الباركود", command=self.generate_barcode, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        btn_gen.pack(side="left", expand=True, fill="x", padx=3)

        btn_save = tk.Button(frame_btn, text="حفظ كصورة PNG", command=self.save_barcode, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        btn_save.pack(side="right", expand=True, fill="x", padx=3)

        # شاشة المعاينة
        frame_preview = tk.LabelFrame(self.tab_barcode, text=" معاينة الصورة ", font=("Arial", 10, "bold"))
        frame_preview.pack(fill="both", expand=True, padx=15, pady=10)

        self.lbl_preview = tk.Label(frame_preview, text="أدخل البيانات واضغط على المعاينة لتوليد الباركود", bg="#FAFAFA")
        self.lbl_preview.pack(fill="both", expand=True, padx=5, pady=5)

    def generate_barcode(self):
        text = self.entry_data.get().strip()
        if not text:
            messagebox.showerror("خطأ", "يرجى إدخال النص أو الرقم المراد تحويله إلى باركود.")
            return

        try:
            code_type = self.combo_type.get()
            barcode_class = barcode.get_barcode_class(code_type)

            writer_options = {
                'module_width': float(self.entry_mod_width.get()),
                'module_height': float(self.entry_mod_height.get()),
                'quiet_zone': float(self.entry_quiet.get()),
                'write_text': False
            }

            bc = barcode_class(text, writer=ImageWriter())
            temp_filename = "temp_preview"
            saved_file = bc.save(temp_filename, options=writer_options)

            img = Image.open(saved_file)
            img_preview = img.copy()
            img_preview.thumbnail((450, 150))
            img_tk = ImageTk.PhotoImage(img_preview)

            self.lbl_preview.config(image=img_tk, text="")
            self.lbl_preview.image = img_tk

        except Exception as e:
            messagebox.showerror("خطأ في التوليد", f"تعذر إنشاء الباركود:\n{str(e)}")

    def save_barcode(self):
        text = self.entry_data.get().strip()
        if not text:
            messagebox.showerror("خطأ", "يرجى توليد الباركود أولاً قبل الحفظ.")
            return

        output_file = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")],
            title="حفظ صورة الباركود"
        )

        if not output_file:
            return

        try:
            code_type = self.combo_type.get()
            barcode_class = barcode.get_barcode_class(code_type)

            writer_options = {
                'module_width': float(self.entry_mod_width.get()),
                'module_height': float(self.entry_mod_height.get()),
                'quiet_zone': float(self.entry_quiet.get()),
                'write_text': False
            }

            base_path = os.path.splitext(output_file)[0]
            bc = barcode_class(text, writer=ImageWriter())
            final_path = bc.save(base_path, options=writer_options)

            messagebox.showinfo("نجاح", f"تم حفظ صورة الباركود بنجاح في:\n{final_path}")

        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء الحفظ:\n{str(e)}")

    # ==================== 2. قسم محول الشفافية ====================
    def setup_transparency_tab(self):
        self.trans_input_path = ""

        lbl_title = tk.Label(self.tab_transparency, text="تحويل الخلفية البيضاء لملف PNG إلى شفافة", font=("Arial", 11, "bold"))
        lbl_title.pack(pady=30)

        self.btn_browse = tk.Button(self.tab_transparency, text="1. اختر صورة PNG", command=self.browse_trans_file, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), width=25, height=2)
        self.btn_browse.pack(pady=10)

        self.lbl_trans_status = tk.Label(self.tab_transparency, text="لم يتم اختيار ملف بعد", fg="gray", font=("Arial", 9))
        self.lbl_trans_status.pack(pady=10)

        self.btn_convert = tk.Button(self.tab_transparency, text="2. تحويل وحفظ كصورة شفافة", command=self.convert_and_save_trans, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=25, height=2, state="disabled")
        self.btn_convert.pack(pady=20)

    def browse_trans_file(self):
        filename = filedialog.askopenfilename(filetypes=[("PNG Images", "*.png")])
        if filename:
            self.trans_input_path = filename
            display_name = filename.split('/')[-1]
            self.lbl_trans_status.config(text=f"الملف المحدد: {display_name}", fg="black")
            self.btn_convert.config(state="normal")

    def convert_and_save_trans(self):
        if not self.trans_input_path:
            return

        output_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")],
            title="حفظ الصورة الشفافة باسم"
        )

        if not output_path:
            return

        try:
            img = Image.open(self.trans_input_path)
            img = img.convert("RGBA")
            datas = img.getdata()

            new_data = []
            for item in datas:
                # إذا كان البكسل أبيض ناصع أو قريب جداً منه
                if item[0] >= 240 and item[1] >= 240 and item[2] >= 240:
                    new_data.append((255, 255, 255, 0)) # جعل قناة Alpha صفر (شفاف)
                else:
                    new_data.append(item)

            img.putdata(new_data)
            img.save(output_path, "PNG")

            messagebox.showinfo("نجاح", "تم تحويل خلفية الصورة إلى شفافة بنجاح!")
            self.lbl_trans_status.config(text="تم التحويل بنجاح!", fg="green")
            self.btn_convert.config(state="disabled")

        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء المعالجة:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = CombinedApp(root)
    root.mainloop()