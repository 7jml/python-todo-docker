from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)
tasks = []

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }
        input[type=text] { width: 70%; padding: 8px; font-size: 16px; }
        button { padding: 8px 16px; font-size: 16px; cursor: pointer; }
        li { font-size: 18px; margin: 8px 0; }
        .done { text-decoration: line-through; color: gray; }
        a { color: red; margin-left: 10px; text-decoration: none; }
    </style>
</head>
<body>
    <h1>My Todo App</h1>
    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter a task..." required>
        <button type="submit">Add Task</button>
    </form>
    <ul>
        {% for i, task in tasks %}
            <li class="{{ 'done' if task['done'] else '' }}">
                {{ task['text'] }}
                <a href="/done/{{ i }}">Done</a>
                <a href="/delete/{{ i }}">Delete</a>
            </li>
        {% endfor %}
    </ul>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML, tasks=enumerate(tasks))

@app.route('/add', methods=['POST'])
def add():
    task_text = request.form.get('task')
    if task_text:
        tasks.append({'text': task_text, 'done': False})
    return redirect(url_for('index'))

@app.route('/delete/<int:i>')
def delete(i):
    tasks.pop(i)
    return redirect(url_for('index'))

@app.route('/done/<int:i>')
def mark_done(i):
    tasks[i]['done'] = True
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
