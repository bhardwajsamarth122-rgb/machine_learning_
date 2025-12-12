def form():
    if request.method == 'POST':
        name=request.form['name']
        return f'Hello {name} !'
    return render_template('form.html')