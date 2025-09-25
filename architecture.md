# Application Architecture

```mermaid
graph TD
    A[Client Browser] --> B[Flask Web Server]
    B --> C[HTML Templates]
    B --> D[Static Files]
    C --> E[index.html]
    C --> F[admission.html]
    D --> G[CSS Styles]
    D --> H[JavaScript Logic]
    
    subgraph Flask Application
        B
        C
        D
    end
    
    subgraph HTML Templates
        E
        F
    end
    
    subgraph Static Assets
        G
        H
    end
```

## Components

1. **Client Browser**: Where users access the application
2. **Flask Web Server**: Serves the web application
3. **HTML Templates**: Main page structure and admission form
4. **Static Files**: CSS and JavaScript assets
5. **index.html**: Main landing page
6. **admission.html**: Admission form for new students
7. **CSS Styles**: Styling and layout
8. **JavaScript Logic**: Interactive functionality